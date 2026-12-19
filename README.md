# Observabilidade e monitoramento para Agentic AI

A primeira etapa da trilha de LLMOps cria um agente Python com LangChain e GPT-6 Luna, ferramentas úteis e tracing self-hosted no Langfuse, com spans OpenTelemetry no Jaeger.

## Início rápido

Na pasta `parte-1-observabilidade/projeto`, copie `.env.example` para `.env`, informe `OPENAI_API_KEY` e execute `docker compose up --build -d`. O Compose sobe o agente, Langfuse e os serviços necessários. A inicialização automática provisiona conta, organização, projeto e chaves locais.

A apresentação da Parte 1 explica arquitetura, configuração, código e demonstração. Consulte `parte-1-observabilidade/projeto/README.md` para os endereços, exemplos de uso e comandos de encerramento.

A Parte 2 acrescenta avaliações e regressão; a Parte 3 integra métricas, dashboards e confiabilidade.
