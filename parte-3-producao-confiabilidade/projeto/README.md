# Projeto final — Parte 3: confiabilidade em produção

A Parte 3 fecha a evolução iniciada na Parte 1. O mesmo agente recebe uma solicitação, registra trace no Langfuse, exporta spans para Jaeger, expõe métricas para Prometheus/Grafana e usa execuções observadas para criar avaliações e proteger mudanças.

## 1. Suba o ambiente

Na pasta `parte-3-producao-confiabilidade/projeto`, crie `.env` a partir de `.env.example` se o arquivo ainda não existir. Depois, preencha `OPENAI_API_KEY` e execute o comando abaixo.

```sh
docker compose up --build -d
```

O Compose inicia agente, Langfuse self-hosted e serviços de apoio, Jaeger, Prometheus e Grafana. Conta, projeto e chaves locais do Langfuse são inicializados automaticamente.

- API: `http://localhost:8000/docs`
- Langfuse: `http://localhost:3000` (aluno@curso.local / agentes-local-2026)
- Jaeger: `http://localhost:16686`
- Prometheus: `http://localhost:9093`
- Grafana: `http://localhost:3001` (admin / admin)

## 2. Investigue a espera no atendimento de senha

1. No [Swagger](http://localhost:8000/docs), abra `POST /chat`, clique em **Try it out**, selecione **Buscar o artigo de senha** e clique em **Execute**.
2. Guarde o `request_id` e o `trace_id`. No Langfuse, abra **Tracing** e confira as versões do agente e do prompt em **Metadata**. No Jaeger, compare `agent.run` e `tool.buscar_artigo`.
3. No Grafana, abra **Curso de agentes → Agente de suporte — SLOs e custos**. Confira a regra `LatenciaP95AcimaDoSLO` no [Prometheus](http://localhost:9093/alerts).
4. Repita a chamada com **Comparar a busca com atraso de 2,5 s**. Na Parte 2, a ferramenta concentrava a espera. Aqui, o evento `demo.injected_latency` aparece em `agent.run`, antes da decisão do agente.
5. Retorne ao exemplo sem atraso e confira o novo trace. Uma chamada lenta isolada pode não disparar o alerta. O p95 dos últimos cinco minutos precisa superar dois segundos por cinco minutos seguidos.

## 3. Guarde casos observados em um dataset Langfuse

O dataset do projeto versiona entradas e expectativas. Sincronize os casos para que o Langfuse possa executar e comparar o agente por item:

```sh
docker compose run --rm --no-deps agente python -m app.langfuse_dataset
```

No Langfuse, abra **Datasets → agente-suporte-v1** e compare um item com `datasets/support-agent-v1.json`. Para transformar uma execução de produção em teste, use **Add to dataset** em um trace, revise a expectativa e normalize o item para os campos do dataset do curso.

## 4. Rode o mesmo agente como experimento

```sh
docker compose run --rm --no-deps agente python -m app.langfuse_experiment
```

O experimento processa sete casos e pode consumir créditos da OpenAI. Para executar a versão simulada, acrescente `--mode mock` ao comando. Em **Experiments → agente-suporte-baseline**, abra itens, traces e scores de conclusão, resposta, ferramentas, argumentos e eficiência. Compare com uma execução posterior para verificar o impacto de uma mudança.

## 5. Simule uma regressão e veja a consequência

Publique o caso controlado de busca duplicada como dataset separado e rode-o em modo mock:

```sh
docker compose run --rm --no-deps agente python -m app.langfuse_dataset --source datasets/repeat-search-regression.json --name agente-suporte-regressoes
docker compose run --rm --no-deps agente python -m app.langfuse_experiment --dataset agente-suporte-regressoes --name regressao-busca-duplicada --mode mock
```

A resposta continua correta, mas `trajectory_efficiency` falha porque a ferramenta foi chamada duas vezes. Em seguida, rode o gate local do CI, também sem chamadas pagas:

```sh
docker compose run --rm --no-deps -e AGENT_MODE=mock agente python -m app.evaluate
docker compose run --rm --no-deps -e AGENT_MODE=mock agente python -m pytest -q
```

O CI executa as verificações a cada push e pull request. Os sete casos de referência devem passar. Um teste separado confirma que o avaliador detecta a busca duplicada.

Para encerrar os serviços e preservar os dados locais, execute `docker compose down`.
