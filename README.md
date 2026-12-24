# Observabilidade e monitoramento para Agentic AI

A trilha evolui o mesmo agente Python, LangChain e GPT-6 Luna do primeiro trace até a operação confiável em produção.

- **Parte 1 — Observabilidade:** enviar solicitações e acompanhar agente e ferramentas no Langfuse e Jaeger.
- **Parte 2 — Métricas e trajetórias:** agregar volume e latência com Prometheus/Grafana e voltar ao trace para investigar uma execução.
- **Parte 3 — Confiabilidade:** transformar falhas observadas em avaliações e regressões, definir SLOs, alertas e resposta a incidentes, e aplicar controles de segurança.

## Projeto integrado

A pasta `parte-3-producao-confiabilidade/projeto/` contém a evolução completa. Na pasta, copie `.env.example` para `.env`, informe `OPENAI_API_KEY` e suba tudo:

```powershell
Copy-Item .env.example .env
# Edite .env e informe OPENAI_API_KEY
docker compose up --build -d
```

O Compose inicia agente, Langfuse self-hosted e serviços de apoio, Jaeger, Prometheus e Grafana. A conta e as chaves locais do Langfuse são provisionadas automaticamente.

- API: `http://localhost:8000/docs`
- Langfuse: `http://localhost:3000`
- Jaeger: `http://localhost:16686`
- Prometheus: `http://localhost:9093`
- Grafana: `http://localhost:3001` (admin / admin)

Comece enviando uma solicitação pelo `POST /chat`. Use o `request_id` para seguir o trace e compare a execução com as métricas agregadas. Cada apresentação conduz a aula em quatro blocos de dez slides: arquitetura, configuração, instrumentação e demonstração.
