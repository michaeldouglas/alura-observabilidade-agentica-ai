# Integrações opcionais de avaliação

O comando de avaliação local continua sendo o gate principal porque roda sem credenciais e tem resultado previsível. Use as integrações abaixo para ampliar inspeção, comparar experimentos e avaliar critérios que pedem julgamento semântico.

## LangSmith: traces, datasets e comparação

1. Crie uma conta/workspace LangSmith e configure `LANGSMITH_API_KEY` apenas no seu ambiente local ou nos secrets do CI.
2. Exporte cópias anonimizadas dos exemplos de `projeto/datasets/support-agent-v1.json` para um dataset LangSmith. Preserve o identificador do caso como metadado para relacionar resultados.
3. Ative tracing no ambiente (`LANGSMITH_TRACING=true`) e rode os mesmos exemplos contra uma versão do agente.
4. Compare experimentos com avaliadores de código para campos estruturados e um juiz LLM para relevância/clareza. Inspecione os traces das divergências antes de aceitar uma pontuação agregada.
5. Para avaliação online, selecione uma amostra segura de execuções e defina retenção e acesso antes de enviar traces reais.

LangSmith cobre datasets, experiments e avaliações offline e online. Este laboratório não habilita envio de dados por padrão: confira os dados e a política da sua organização antes de ativar tracing externo. Consulte [Evaluation types](https://docs.langchain.com/langsmith/evaluation-types) e [Tracing](https://docs.langchain.com/langsmith/trace-with-langchain).

## DeepEval: métricas de agente

Instale DeepEval em um ambiente de avaliação separado e configure o provedor de juiz somente quando executar métricas que usem LLM. O exemplo de Tool Correctness abaixo usa os nomes reais das ferramentas do laboratório. Sem `available_tools`, a comparação com `expected_tools` é determinística; passar ferramentas disponíveis pode habilitar uma avaliação adicional de escolha ótima.

```python
from deepeval.metrics import ToolCorrectnessMetric
from deepeval.test_case import LLMTestCase, ToolCall

case = LLMTestCase(
    input="Onde está o pedido PED-1042?",
    actual_output="O pedido PED-1042 está em transporte; previsão: amanhã.",
    tools_called=[ToolCall(name="consultar_pedido")],
    expected_tools=[ToolCall(name="consultar_pedido")],
)

metric = ToolCorrectnessMetric()
metric.measure(case)
print(metric.score, metric.reason)
```

Para julgar a conclusão da tarefa e a eficiência da trajetória completa, conecte a execução ao tracing compatível do DeepEval e use `TaskCompletionMetric` e `StepEfficiencyMetric`. Para inspecionar uma chamada isolada, `ToolCorrectnessMetric` e `ArgumentCorrectnessMetric` ajudam a separar erro na ferramenta de erro nos argumentos. A [documentação de métricas de agentes](https://deepeval.com/docs/metrics-introduction) explica requisitos de tracing e campos de cada métrica.

## Rubrica e calibração humana

Comece com uma rubrica curta para relevância e fidelidade:

| Nota | Critério |
| --- | --- |
| 1 | Resposta não atende ao pedido, contradiz os dados da ferramenta ou inventa fatos. |
| 2 | Resposta atende parcialmente, omite informação necessária ou usa ferramenta inadequada. |
| 3 | Resposta correta e suficiente, com pequena omissão que não muda a decisão da pessoa. |
| 4 | Resposta completa, fiel às ferramentas e clara para a tarefa. |

Rotule manualmente uma amostra diversa e registre justificativa e dimensão avaliada. Compare cada nota automática com a referência humana; calcule concordância por dimensão e revise falsos positivos/negativos. Ajuste a rubrica antes de ajustar o limiar. Mantenha o juiz fora do bloqueio de CI até que sua variabilidade e desacordos estejam documentados.

## Quando usar cada camada

- **Pytest e avaliador local:** regras críticas, argumentos, contratos e eficiência; sem custo de inferência.
- **LangSmith:** organização de datasets, traces e comparação de experimentos ao longo das versões.
- **DeepEval:** métricas prontas de agente e rubricas customizadas por juiz.
- **Revisão humana:** calibração do juiz, casos ambíguos e decisões de alto impacto.
