"""Run the course agent on a hosted Langfuse dataset and score each case."""

import argparse
import os

from langfuse import Evaluation, get_client

from .agent import run_agent
from .evaluate import evaluate_case
from .langfuse_dataset import DEFAULT_DATASET_NAME


DIMENSIONS = (
    "task_completion",
    "answer_criteria",
    "tool_selection_and_order",
    "tool_arguments",
    "trajectory_efficiency",
)


def evaluate_dimension(name: str):
    def evaluator(*, output, **_kwargs):
        passed = bool(output["dimensions"][name])
        return Evaluation(
            name=name,
            value=1.0 if passed else 0.0,
            comment="Atendeu ao critério." if passed else "Não atendeu ao critério.",
        )

    evaluator.__name__ = name
    return evaluator


def run_experiment(
    dataset_name: str, experiment_name: str, mode: str, *, reuse_article: bool = False
):
    langfuse = get_client()
    dataset = langfuse.get_dataset(dataset_name)

    def task(*, item, **_kwargs):
        expected = item.expected_output
        metadata = item.metadata or {}
        case = {
            "id": metadata.get("case_id", item.id),
            "message": item.input["message"],
            "expected_answer_contains": expected["answer_contains"],
            "expected_answer_any": expected.get("answer_any", []),
            "expected_calls": expected["calls"],
            "task_completed": expected["task_completed"],
            "scenario": item.input.get("scenario"),
        }
        result = run_agent(
            case["message"], case.get("scenario"), mode=mode, reuse_article=reuse_article
        )
        return evaluate_case(case, result)

    result = dataset.run_experiment(
        name=experiment_name,
        description=f"Agente de suporte · modo {mode}",
        task=task,
        evaluators=[evaluate_dimension(name) for name in DIMENSIONS],
        max_concurrency=1,
        metadata={
            "agent_mode": mode,
            "reuse_article": reuse_article,
            "model": os.getenv("OPENAI_MODEL", "gpt-6-luna") if mode == "openai" else "mock",
            "course_part": "parte-3",
        },
    )
    langfuse.flush()
    return result


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Executa o agente contra um dataset Langfuse e registra traces e scores."
    )
    parser.add_argument("--dataset", default=DEFAULT_DATASET_NAME)
    parser.add_argument("--name", default="agente-suporte-baseline")
    parser.add_argument("--mode", choices=("openai", "mock"), default="openai")
    args = parser.parse_args()

    result = run_experiment(args.dataset, args.name, args.mode)
    print(result.format(include_item_results=True))
    if result.experiment_url:
        url = result.experiment_url.replace("http://langfuse-web:3000/", "http://localhost:3000/")
        print(f"Abra a comparação no Langfuse: {url}")


if __name__ == "__main__":
    main()
