"""Reproduz e corrige a busca duplicada no Langfuse sem chamar a OpenAI."""

from .langfuse_dataset import DEFAULT_DATASET_NAME, DEFAULT_SOURCE, sync_dataset
from .langfuse_experiment import run_experiment


def run_and_check(dataset: str, name: str, *, reuse_article: bool = False) -> dict:
    result = run_experiment(dataset, name, "mock", reuse_article=reuse_article)
    outputs = {}
    for item in result.item_results:
        output = item.output
        if not output or output["id"] in outputs:
            raise RuntimeError(f"{name} recebeu um resultado ausente ou duplicado.")
        outputs[output["id"]] = output

    if result.experiment_url:
        url = result.experiment_url.replace("http://langfuse-web:3000/", "http://localhost:3000/")
        print(f"{name}  {url}")
    return outputs


def main() -> int:
    count = sync_dataset(DEFAULT_SOURCE, DEFAULT_DATASET_NAME, "Casos de referência do agente.")
    reference = run_and_check(DEFAULT_DATASET_NAME, "referencia-suporte")
    passed = sum(item["passed"] for item in reference.values())
    print(f"Referência  {passed}/{count} casos aprovados")

    dataset = "agente-suporte-regressoes"
    sync_dataset(DEFAULT_SOURCE.with_name("repeat-search-regression.json"), dataset, "Busca duplicada")
    case_id = "senha_repeticao_controlada"
    before = run_and_check(dataset, "v1-busca-duplicada")[case_id]
    after = run_and_check(dataset, "v2-busca-reutilizada", reuse_article=True)[case_id]
    for version, item in (("v1", before), ("v2", after)):
        status = "PASS" if item["passed"] else "FAIL"
        print(f"{version}  |  buscas: {len(item['calls'])}  |  {status}")
    same_answer = before["answer"] == after["answer"]
    print("Mesma resposta?", "sim" if same_answer else "não")
    verified = (
        len(reference) == passed == count > 0
        and before["dimensions"]["answer_criteria"]
        and not before["dimensions"]["trajectory_efficiency"]
        and len(before["calls"]) == 2
        and after["passed"]
        and len(after["calls"]) == 1
        and same_answer
    )
    print("Correção confirmada." if verified else "Revise os resultados no Langfuse.")
    return 0 if verified else 1


if __name__ == "__main__":
    raise SystemExit(main())
