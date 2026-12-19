# Parte 1 — Observabilidade do agente com Langfuse

## Objetivo

Subir um agente real em Python, LangChain e OpenAI junto com Langfuse self-hosted e reconstruir execuções completas, desde a requisição até as chamadas de ferramentas.

## Conceitos

- Traces, spans, gerações e a diferença entre a trilha do agente e os spans HTTP.
- Instrumentação automática de agente, chamadas ao modelo e ferramentas pelo callback do Langfuse.
- OpenTelemetry para instrumentar a API e enviar spans ao Jaeger.
- Inspeção de argumentos, resultados, duração e falhas das ferramentas.
- Diagnóstico de escolhas de ferramenta, repetições e roteamento incorreto.

## Subir e configurar

Abra a pasta 'projeto' e siga o [guia do laboratório](projeto/README.md). O comando '.\start.ps1' inicia Langfuse, Jaeger e a API. Na primeira execução, crie usuário, organização, projeto e chaves no Langfuse. Preencha as chaves do Langfuse e a chave OpenAI em '.env'; execute o script de novo para ativar o trace do agente.

Langfuse e Jaeger mostram perspectivas complementares: Langfuse apresenta o ciclo agêntico, as gerações e as ferramentas; Jaeger apresenta a instrumentação HTTP/OTel.

Como leitura comparativa, investigue AgentOps para observabilidade centrada em sessões de agentes e compare seus conceitos com as execuções e gerações inspecionadas no Langfuse. O projeto implementa Langfuse como backend principal para manter a inicialização do laboratório reproduzível.

## Atividades

1. Execute uma consulta de pedido e localize no Langfuse a geração, a ferramenta escolhida e o retorno.
2. Compare uma consulta respondida sem ferramenta com uma que consulta o pedido. Justifique a decisão do agente.
3. Consulte um pedido inexistente. Localize a falha, compare a observação da ferramenta com a resposta final e proponha o tratamento.
4. Peça uma orientação de senha e depois solicite abertura de chamado. Compare o número e a ordem dos passos.
5. Identifique dados que não devem ser registrados em ambientes reais e proponha uma política de mascaramento.

## Resultado esperado

A pessoa estudante consegue localizar uma execução no Langfuse, explicar a trajetória e distinguir uma falha de ferramenta de uma falha no transporte HTTP.
