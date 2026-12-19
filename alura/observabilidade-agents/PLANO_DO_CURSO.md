# Plano do curso

## Trilha LLMOps — Aprofundamento em Engenharia de Agentes de IA

### Curso 1: Observabilidade e Monitoramento de Agentes de IA

Especialização intermediária/avançada em engenharia de aplicações com modelos e agentes de IA para ambientes de produção. O curso amplia a carreira de Engenharia de Agentes de IA com práticas de operação, avaliação contínua, monitoramento e confiabilidade.

## Objetivo

Capacitar a pessoa estudante a instrumentar e analisar execuções de agentes, avaliar respostas e trajetórias, identificar falhas e regressões e estabelecer mecanismos de monitoramento e confiabilidade. O curso parte dos fundamentos de observabilidade de LLMs, agentes e tool calling.

## Projeto integrador

Um agente de suporte técnico em Python, LangChain e OpenAI com ferramentas fictícias de busca em base de conhecimento, consulta de pedido e abertura de chamado. Langfuse self-hosted faz parte do laboratório desde o primeiro exemplo. OpenTelemetry e Jaeger oferecem contexto complementar para a API e seus spans.

A chave OpenAI é fornecida pela pessoa estudante por arquivo local .env. Avaliações offline e CI usam um modo mock determinístico que não chama serviços pagos. O mesmo projeto evolui nas três partes e branches.

## Organização em branches

| Branch | Pasta | Resultado da etapa |
| --- | --- | --- |
| parte-1-observabilidade | parte-1-observabilidade/projeto | Agente LangChain/OpenAI, Langfuse, ferramentas e diagnóstico de traces |
| parte-2-avaliacao-regressao | parte-2-avaliacao-regressao/projeto | Dataset, métricas, DeepEval, testes e gate automatizado |
| parte-3-producao-confiabilidade | parte-3-producao-confiabilidade/projeto | Dashboards, alertas, custos, segurança e resposta a incidentes |

As branches são cumulativas. Cada uma acrescenta uma pasta com guia e cópia executável do estágio. A pasta projeto da raiz acompanha a versão atual da branch. main reúne as três partes e o projeto final.

## Parte 1 — Observabilidade e análise de execuções

- Relação entre traces, runs, spans, gerações e contexto de correlação.
- Instrumentação de agente LangChain, modelo e ferramentas com callback do Langfuse.
- Instrumentação HTTP com conceitos OpenTelemetry e exportação para Jaeger.
- Inspeção de argumentos, resultados, erros, duração e trajetória do agente.
- Identificação de loops, tentativas repetidas, chamadas redundantes e falhas de roteamento.
- Comparação de execuções bem-sucedidas e problemáticas.

## Parte 2 — Avaliação, testes e prevenção de regressões

- Dataset versionado com tarefas, casos extremos e falhas conhecidas.
- Avaliação de resposta final, conclusão de tarefa, escolha de ferramenta, argumentos e trajetória.
- Métricas determinísticas, rubricas e LLM-as-a-Judge calibrado contra referência humana.
- DeepEval e Pytest em avaliações de componentes e trajetórias completas.
- Comparação de prompts, modelos, ferramentas e versões do agente.
- Quality gate em CI/CD com limites explícitos de qualidade e variabilidade.

## Parte 3 — Produção, desempenho, segurança e confiabilidade

- SLIs/SLOs de qualidade, latência e sucesso; p50/p95, tokens e custo por tarefa.
- Dashboards, alertas e amostragem de traces.
- Triagem de degradações, análise de causa raiz e investigação de incidentes.
- Timeouts, retries limitados, fallback e rollback.
- Mascaramento, retenção, controle de acesso e rastreabilidade de versões.
- Monitoramento de prompt injection, uso indevido de ferramentas e revisão humana.
- Exercício prático de degradação com correção validada pelo dataset da Parte 2.

## Execução do laboratório

- Docker Desktop com Compose v2, Git e PowerShell para o script de bootstrap.
- A primeira execução baixa o Compose oficial do Langfuse self-hosted pinado a uma versão.
- Langfuse executa sete serviços; recomenda-se 16 GiB de memória disponível e cerca de 1 GB para baixar imagens.
- A pessoa estudante cria chaves de projeto localmente e fornece OPENAI_API_KEY em .env. Nenhum segredo entra no Git.
- O modo mock fornece avaliações reproduzíveis e testes de CI sem credenciais.

## Resultados de aprendizagem

Ao concluir, a pessoa estudante consegue:

1. Reconstruir e explicar uma trajetória de agente a partir de traces e spans.
2. Projetar avaliações de respostas, ferramentas e trajetórias.
3. detectar regressões antes de publicar alterações.
4. Relacionar qualidade, desempenho, latência e custo.
5. Definir indicadores, alertas e procedimentos de diagnóstico e recuperação.
6. Aplicar medidas de privacidade e segurança aos dados de observabilidade.
