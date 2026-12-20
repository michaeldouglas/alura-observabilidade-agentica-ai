# Observabilidade e monitoramento para Agentic AI

Na Parte 2, o agente da Parte 1 passa a ter avaliação automatizada de respostas e trajetórias, datasets versionados, testes Pytest e quality gates no CI. O modelo do agente é GPT-6 Luna.

## Início rápido

Na pasta `parte-2-avaliacao-regressao/projeto`, copie `.env.example` para `.env`, informe `OPENAI_API_KEY` e execute `docker compose up --build -d`. O Compose sobe agente, Langfuse self-hosted, Jaeger e seus serviços de apoio com as chaves de demonstração configuradas automaticamente.

Para avaliar o dataset e executar os testes em modo mock, sem chamadas pagas à OpenAI:

```powershell
docker compose run --build --rm --no-deps -e AGENT_MODE=mock agente python -m app.evaluate
docker compose run --build --rm --no-deps -e AGENT_MODE=mock agente python -m pytest -q
```

A apresentação da Parte 2 percorre arquitetura, configuração, implementação e demonstração. A Parte 3 evolui o mesmo projeto com métricas, dashboards e confiabilidade.
