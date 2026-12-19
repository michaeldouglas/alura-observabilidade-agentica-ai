# Projeto integrador — Parte 3: produção e confiabilidade

A etapa final evolui o mesmo agente da Parte 2 com métricas Prometheus, dashboard Grafana, alertas, análise de custo e latência, identificação de versão, mascaramento de atributos OpenTelemetry e proteção didática contra prompt injection. Langfuse continua registrando as trajetórias.

## Iniciar

Pré-requisitos: Docker Desktop atualizado com Compose v2.20.3 ou superior, pelo menos 16 GiB de memória disponível e uma chave de API da OpenAI.

Na pasta `parte-3-producao-confiabilidade/projeto`, copie `.env.example` para `.env`, informe apenas `OPENAI_API_KEY` e suba tudo com:

```powershell
Copy-Item .env.example .env
# Edite .env e informe OPENAI_API_KEY
docker compose up --build -d
```

O Compose inclui o agente, Langfuse self-hosted e seus serviços de apoio, Jaeger, Prometheus e Grafana. Langfuse cria automaticamente a conta local `aluno@curso.local` (senha `agentes-local-2026`), a organização, projeto e chaves usadas pelo agente. A primeira inicialização pode levar alguns minutos.

O Grafana já inicia com o datasource Prometheus e o dashboard **Agente de suporte — SLOs e custos** provisionados. Abra `http://localhost:3001` (admin / admin) e escolha a pasta “Curso de agentes”. A API, Langfuse, Jaeger e Prometheus ficam em `http://localhost:8000/docs`, `http://localhost:3000`, `http://localhost:16686` e `http://localhost:9093`. Após enviar uma solicitação ao agente, aguarde algumas coletas do Prometheus para preencher os painéis.

## Avaliação e testes

Depois do primeiro build, rode o dataset e os testes Pytest no modo mock, sem chamadas pagas à OpenAI:

```powershell
docker compose run --rm --no-deps -e AGENT_MODE=mock agente python -m app.evaluate
docker compose run --rm --no-deps -e AGENT_MODE=mock agente python -m pytest -q
```

O relatório fica em `reports/latest.json`. Faça solicitações pela API e compare duração, erros, chamadas de ferramentas e estimativas didáticas no dashboard. O campo `cenario= lentidao_ferramenta` reproduz latência; os textos de custo e tokens são estimativas artificiais para o exercício, não uso nem preços reais.

Para parar sem apagar os dados: `docker compose down`. Para remover também os volumes locais: `docker compose down -v`.
