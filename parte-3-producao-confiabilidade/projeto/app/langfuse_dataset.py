"""Sync versioned course cases to a self-hosted Langfuse dataset."""

import argparse
import json
from pathlib import Path

from langfuse import get_client
from langfuse.api import NotFoundError


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = PROJECT_ROOT / "datasets" / "support-agent-v1.json"
DEFAULT_DATASET_NAME = "agente-suporte-v1"


def ensure_dataset(langfuse, name: str, description: str) -> None:
    try:
        langfuse.get_dataset(name)
    except NotFoundError:
        langfuse.create_dataset(name=name, description=description)


def sync_dataset(source: Path, name: str, description: str) -> int:
    langfuse = get_client()
    ensure_dataset(langfuse, name, description)
    cases = json.loads(source.read_text(encoding="utf-8"))

    for case in cases:
        langfuse.create_dataset_item(
            dataset_name=name,
            id=case["id"],
            input={
                "message": case["message"],
                "scenario": case.get("scenario"),
            },
            expected_output={
                "answer_contains": case["expected_answer_contains"],
                "answer_any": case.get("expected_answer_any", []),
                "calls": case["expected_calls"],
                "task_completed": case["task_completed"],
            },
            metadata={
                "case_id": case["id"],
                "source": source.name,
                "course_part": "parte-3",
            },
        )

    langfuse.flush()
    return len(cases)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Publica os casos versionados do curso em um dataset Langfuse."
    )
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--name", default=DEFAULT_DATASET_NAME)
    parser.add_argument(
        "--description",
        default="Casos versionados para avaliar respostas e trajetórias do agente de suporte.",
    )
    args = parser.parse_args()

    count = sync_dataset(args.source, args.name, args.description)
    print(f"Dataset Langfuse '{args.name}': {count} casos sincronizados.")


if __name__ == "__main__":
    main()
