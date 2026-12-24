import argparse
import json
import unicodedata
from pathlib import Path

from .agent import run_agent


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATASET = PROJECT_ROOT / "datasets" / "support-agent-v1.json"
DEFAULT_REPORT = PROJECT_ROOT / "reports" / "latest.json"


def _normalize(text: str) -> str:
    text = unicodedata.normalize("NFKC", text).casefold()
    return " ".join(text.split())


def _answer_matches(case: dict, answer: str) -> bool:
    text = _normalize(answer)
    required = case["expected_answer_contains"]
    alternatives = case.get("expected_answer_any", [])
    return all(_normalize(item) in text for item in required) and (
        not alternatives or any(_normalize(item) in text for item in alternatives)
    )


def evaluate_case(case: dict, result: dict) -> dict:
    actual_calls = [
        {"tool": step["tool"], "arguments": step["arguments"]}
        for step in result["trajectory"]
        if "tool" in step
    ]
    dimensions = {
        "task_completion": result.get("task_completed") == case["task_completed"],
        "answer_criteria": _answer_matches(case, result["answer"]),
        "tool_selection_and_order": [call["tool"] for call in actual_calls]
        == [call["tool"] for call in case["expected_calls"]],
        "tool_arguments": actual_calls == case["expected_calls"],
        "trajectory_efficiency": len(actual_calls)
        == len({(call["tool"], json.dumps(call["arguments"], sort_keys=True)) for call in actual_calls}),
    }
    return {
        "id": case["id"],
        "passed": all(dimensions.values()),
        "score": round(sum(dimensions.values()) / len(dimensions), 2),
        "dimensions": dimensions,
        "answer": result["answer"],
        "calls": actual_calls,
    }


def run_evaluation(dataset_path: Path = DEFAULT_DATASET) -> dict:
    cases = json.loads(dataset_path.read_text(encoding="utf-8"))
    results = []
    for case in cases:
        result = run_agent(case["message"], case.get("scenario"), mode="mock")
        results.append(evaluate_case(case, result))

    passed = sum(result["passed"] for result in results)
    score = round(sum(result["score"] for result in results) / len(results), 2) if results else 0
    return {
        "dataset": dataset_path.name,
        "cases": len(results),
        "passed": passed,
        "failed": len(results) - passed,
        "score": score,
        "gate": "PASS" if results and passed == len(results) and score >= 0.9 else "FAIL",
        "results": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Avalia respostas e trajetórias do agente.")
    parser.add_argument("--dataset", type=Path, default=DEFAULT_DATASET)
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT)
    args = parser.parse_args()

    report = run_evaluation(args.dataset)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["gate"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
