# Observabilidade e monitoramento para Agentic AI

Curso prático intermediário e avançado da trilha de LLMOps da carreira de Engenharia de Agentes de IA. O mesmo agente em Python, LangChain e GPT-6 Luna evolui por três partes até uma stack local observável e avaliada.

## Percurso do curso

As branches são sequenciais: a Parte 2 inclui a Parte 1; a Parte 3 inclui as anteriores; `main` reúne o projeto final.

1. [Parte 1 — Observabilidade](parte-1-observabilidade/aula.html): agente, ferramentas, Langfuse self-hosted, OpenTelemetry e Jaeger.
2. [Parte 2 — Avaliação e regressão](parte-2-avaliacao-regressao/aula.html): datasets, avaliação de trajetórias, Pytest e quality gate de CI.
3. [Parte 3 — Produção e confiabilidade](parte-3-producao-confiabilidade/aula.html): métricas, dashboards, alertas, custo, latência, privacidade e incidentes.

## Início rápido

Com Docker Desktop atualizado (Compose v2.20.3 ou superior) e uma chave OpenAI, abra `parte-3-producao-confiabilidade/projeto`, copie `.env.example` para `.env`, preencha `OPENAI_API_KEY` e rode:

```powershell
Copy-Item .env.example .env
# Edite .env e informe OPENAI_API_KEY
docker compose up --build -d
```

O comando inicia a API, Langfuse self-hosted, Jaeger, Prometheus e Grafana. Langfuse cria automaticamente usuário, organização, projeto e chaves locais. Endereços: API `http://localhost:8000/docs`, Langfuse `http://localhost:3000`, Jaeger `http://localhost:16686`, Prometheus `http://localhost:9093` e Grafana `http://localhost:3001`. A primeira inicialização baixa várias imagens e pode levar alguns minutos.

Avaliações e Pytest usam modo mock para não fazer chamadas pagas à OpenAI. Os projetos de cada parte contêm os comandos de operação e os slides HTML conduzem a aula.
