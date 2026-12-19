# Projeto integrador

Agente de suporte em Python, LangChain e GPT-6 Luna com ferramentas, traces Langfuse, spans OpenTelemetry, avaliações, métricas Prometheus e dashboard Grafana.

Na pasta deste projeto, copie `.env.example` para `.env`, preencha somente `OPENAI_API_KEY` e inicie tudo:

```powershell
Copy-Item .env.example .env
# Edite .env e informe OPENAI_API_KEY
docker compose up --build -d
```

O Compose inicializa agente, Langfuse self-hosted, Jaeger, Prometheus e Grafana, incluindo os serviços de apoio do Langfuse. No primeiro uso, ele cria usuário `aluno@curso.local` (senha `agentes-local-2026`), organização, projeto e chaves locais. Reserve memória e disco para baixar as imagens; a inicialização do Langfuse pode levar alguns minutos.

- API: `http://localhost:8000/docs`
- Langfuse: `http://localhost:3000`
- Jaeger: `http://localhost:16686`
- Prometheus: `http://localhost:9093`
- Grafana: `http://localhost:3001` (admin / admin); dashboard **Agente de suporte — SLOs e custos** e datasource Prometheus já provisionados

Depois do primeiro build, avaliação e testes rodam em modo mock sem chamadas pagas: `docker compose run --rm --no-deps -e AGENT_MODE=mock agente python -m app.evaluate` e `docker compose run --rm --no-deps -e AGENT_MODE=mock agente python -m pytest -q`.

Para parar: `docker compose down`. Para remover também os dados locais: `docker compose down -v`. Credenciais fixas e estimativas são apenas para o laboratório local, não para produção.
