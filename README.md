# Observabilidade e monitoramento para Agentic AI

A trilha evolui um agente Python, LangChain e GPT-6 Luna do primeiro trace até a operação confiável em produção.

- **Parte 1 — Observabilidade:** envie solicitações e acompanhe agente e ferramentas no Langfuse e Jaeger.
- **Parte 2 — Métricas e trajetórias:** provoque solicitações pela API, agregue volume e latência com Prometheus/Grafana e volte ao trace para investigar.
- **Parte 3 — Confiabilidade:** transforme falhas observadas em avaliações e regressões; complete com SLOs, alertas, segurança e resposta a incidentes.

## Parte 2: iniciar

Na pasta `parte-2-avaliacao-regressao/projeto`, copie `.env.example` para `.env`, informe `OPENAI_API_KEY` e suba a stack:

```powershell
Copy-Item .env.example .env
# Edite .env e informe OPENAI_API_KEY
docker compose up --build -d
```

Depois abra `http://localhost:8000/docs`, envie uma solicitação em `POST /chat` e siga o `request_id` no Langfuse (`http://localhost:3000`) e Jaeger (`http://localhost:16686`). O dashboard provisionado fica no Grafana (`http://localhost:3001`); o Prometheus coleta em `http://localhost:9093`.

A apresentação de cada parte conduz a aula em quatro blocos de dez slides: arquitetura, configuração, instrumentação e demonstração.
