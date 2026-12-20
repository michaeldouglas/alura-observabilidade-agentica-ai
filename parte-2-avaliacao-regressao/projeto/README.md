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

## Da execução à avaliação no Langfuse

Esta parte continua o agente da Parte 1. O trace mostra o que aconteceu em uma solicitação; o dataset transforma solicitações representativas em casos repetíveis; o experimento executa o mesmo agente em cada caso e grava execução e scores no Langfuse. Assim, uma mudança no agente pode ser comparada com a versão anterior antes de chegar ao aluno ou cliente.

### 1. Publique os casos de avaliação

Na pasta `parte-2-avaliacao-regressao/projeto`, envie o dataset versionado do repositório para o Langfuse self-hosted:

```powershell
docker compose run --build --rm --no-deps agente python -m app.langfuse_dataset
```

Abra **Datasets → agente-suporte-v1** em `http://localhost:3000`. Compare os seis itens com `datasets/support-agent-v1.json`: cada um tem uma entrada, uma resposta esperada, ferramentas e argumentos esperados. O arquivo no Git é a fonte versionada; o Langfuse hospeda os casos e permite comparar execuções.

### 2. Rode o agente real sobre esse dataset

```powershell
docker compose run --build --rm --no-deps agente python -m app.langfuse_experiment
```

O comando usa `OPENAI_API_KEY` e o modelo `gpt-6-luna` configurado no Compose. Ele executa seis solicitações reais, então pode consumir créditos. No Langfuse, abra **Experiments → agente-suporte-baseline** e inspecione cada item: entrada, resposta, trace, chamadas de ferramentas, latência, tokens e cinco scores. O experimento guarda a evidência por caso e fornece uma referência para comparar uma nova execução depois de mudar prompt, modelo ou ferramentas.

Os critérios são determinísticos: conclusão da tarefa, conteúdo esperado, seleção/ordem de ferramentas, argumentos e eficiência da trajetória. Uma resposta pode estar certa e ainda falhar se o agente fizer uma chamada redundante.

### 3. Reproduza uma falha sem chamadas pagas

A fixture `datasets/repeat-search-regression.json` representa uma busca duplicada. Publique-a como dataset separado para manter intacto o baseline:

```powershell
docker compose run --build --rm --no-deps agente python -m app.langfuse_dataset --source datasets/repeat-search-regression.json --name agente-suporte-regressoes
docker compose run --rm --no-deps agente python -m app.langfuse_experiment --dataset agente-suporte-regressoes --name regressao-busca-duplicada --mode mock
```

No experimento **regressao-busca-duplicada**, confira o mesmo caso e seus scores: a resposta atende ao critério, mas `trajectory_efficiency` falha porque `buscar_artigo` foi chamada duas vezes. Em produção, uma chamada extra pode aumentar latência e custo, consumir limite de API ou repetir um efeito externo. O valor da regressão é mostrar exatamente que dimensão piorou e em qual caso, para orientar uma correção no agente.

### 4. Transforme um trace real em caso futuro

Na aba **Traces**, abra uma execução interessante da Parte 1 e use **Add to dataset**. Revise o item: mantenha a solicitação em `input.message` e preencha `expected_output` com `answer_contains`, `calls` e `task_completed`, conforme os itens do dataset do curso. A saída observada no trace é evidência para elaborar a expectativa; ela não deve ser aceita automaticamente como resposta correta. Sincronize ou revise o caso antes de incluí-lo em um experimento.

### 5. Preserve um gate reproduzível no CI

Langfuse é onde comparamos experimentos e investigamos traces. Para o bloqueio automático de pull requests, o projeto mantém também a avaliação determinística local e os testes:

```powershell
docker compose run --build --rm --no-deps -e AGENT_MODE=mock agente python -m app.evaluate
docker compose run --build --rm --no-deps -e AGENT_MODE=mock agente python -m pytest -q
```

A avaliação padrão gera `reports/latest.json` (6 de 6 casos aprovados). O relatório é artefato de diagnóstico do gate, não o resultado didático principal. Para ver o gate falhar na regressão controlada:

```powershell
docker compose run --rm --no-deps -e AGENT_MODE=mock agente python -m app.evaluate --dataset datasets/repeat-search-regression.json --report reports/duplicate-call-regression.json
```

O código de saída `1` e `gate: FAIL` são esperados nesse último comando. A GitHub Actions roda o dataset padrão e Pytest em push e pull request; uma regressão reproduzível bloqueia o merge até o comportamento voltar a cumprir os critérios.

Para parar a stack: `docker compose down`. Para apagar os dados locais dos serviços: `docker compose down -v`.
