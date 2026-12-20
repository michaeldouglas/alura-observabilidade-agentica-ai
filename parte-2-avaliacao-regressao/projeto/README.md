# Projeto — Parte 2: avaliação e regressão

A evolução da Parte 1 acrescenta datasets versionados, avaliação determinística de resposta e trajetória, testes Pytest e um quality gate em CI. O agente continua em Python, LangChain e GPT-6 Luna, com observabilidade no Langfuse self-hosted.

## Iniciar

Pré-requisitos: Docker Desktop atualizado com Compose v2.20.3 ou superior, pelo menos 16 GiB de memória disponível e uma chave de API da OpenAI.

Na pasta `parte-2-avaliacao-regressao/projeto`, copie `.env.example` para `.env`, informe somente `OPENAI_API_KEY` e execute:

```powershell
Copy-Item .env.example .env
# Edite .env e informe OPENAI_API_KEY
docker compose up --build -d
```

O Compose inicia o agente, Langfuse self-hosted, Jaeger, Postgres, ClickHouse, Redis e MinIO. Langfuse cria automaticamente o usuário local `aluno@curso.local`, a senha `agentes-local-2026`, a organização, o projeto e as chaves usadas pelo agente. A primeira inicialização pode levar alguns minutos.

Interfaces: API `http://localhost:8000/docs`, Langfuse `http://localhost:3000`, Jaeger `http://localhost:16686`.

## Avaliação e testes

Após a imagem da API ser construída, rode o dataset determinístico e os testes em modo mock, sem chamadas pagas à OpenAI:

```powershell
docker compose run --build --rm --no-deps -e AGENT_MODE=mock agente python -m app.evaluate
docker compose run --build --rm --no-deps -e AGENT_MODE=mock agente python -m pytest -q
```

O primeiro `PASS` (6 de 6 casos) é o **baseline**: a referência do comportamento atual. Rode a mesma avaliação depois de uma mudança no agente e compare os relatórios; assim você identifica regressões antes de publicar.

O avaliador lê `datasets/support-agent-v1.json` por padrão. Cada objeto do JSON é um caso: `message` é a entrada; `expected_answer_contains`, `expected_calls` e `task_completed` descrevem o resultado esperado. O Compose monta `datasets` para que o avaliador use o arquivo local e grava o resultado em `reports/latest.json`, visível na pasta `projeto/reports` mesmo após o container temporário ser removido. Compare `gate`, `passed` e `failed`; em `results`, confira as dimensões, a resposta e as chamadas observadas.

Para reproduzir uma regressão controlada, rode o caso que simula uma chamada de ferramenta duplicada:

```powershell
docker compose run --build --rm --no-deps -e AGENT_MODE=mock agente python -m app.evaluate --dataset datasets/repeat-search-regression.json --report reports/duplicate-call-regression.json
```

Nesse cenário, a resposta está correta, mas a eficiência da trajetória falha. O `gate: FAIL` e o código de saída `1` são esperados: o relatório prova que a avaliação detectou a regressão. A CI executa as verificações padrão e bloqueia a mudança quando o quality gate falha.

Para parar a stack: `docker compose down`. Para apagar os dados locais dos serviços: `docker compose down -v`.
