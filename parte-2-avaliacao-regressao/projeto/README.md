# Projeto — Parte 2: observabilidade de métricas e trajetórias

A evolução da Parte 1 acrescenta métricas Prometheus e um dashboard Grafana ao mesmo agente. O aluno envia solicitações pela API, segue cada execução no Langfuse/Jaeger e compara o padrão agregado no Grafana.

## Iniciar

Pré-requisitos: Docker Desktop atualizado com Compose v2.20.3 ou superior, pelo menos 16 GiB de memória disponível e uma chave de API da OpenAI.

Na pasta `parte-2-avaliacao-regressao/projeto`, copie `.env.example` para `.env`, informe somente `OPENAI_API_KEY` e execute:

```powershell
Copy-Item .env.example .env
# Edite .env e informe OPENAI_API_KEY
docker compose up --build -d
```

O Compose inicia o agente, Langfuse self-hosted, Jaeger, Prometheus, Grafana, Postgres, ClickHouse, Redis e MinIO. Langfuse cria automaticamente o usuário local `aluno@curso.local`, a senha `agentes-local-2026`, a organização, o projeto e as chaves usadas pelo agente. A primeira inicialização pode levar alguns minutos.

Interfaces: API `http://localhost:8000/docs`, métricas `http://localhost:8000/metrics`, Langfuse `http://localhost:3000`, Jaeger `http://localhost:16686`, Prometheus `http://localhost:9093`, Grafana `http://localhost:3001`.

## Envie solicitações e observe o comportamento

A Parte 1 ensinou a abrir um trace. Nesta continuação, o mesmo agente expõe métricas operacionais: volume de solicitações, latência da API e duração e resultado de cada ferramenta. O dashboard mostra padrões entre várias requisições; Langfuse e Jaeger continuam sendo o caminho para explicar uma execução específica.

### 1. Faça uma solicitação real ao agente

Abra `http://localhost:8000/docs`, expanda `POST /chat` e clique em **Try it out**. Envie:

```json
{
  "mensagem": "Use buscar_artigo com o termo senha e explique como redefinir minha senha."
}
```

Clique em **Execute**. A resposta traz `request_id`, `trace_id`, resposta e trajetória. Essa chamada usa o agente e o modelo definidos no `.env`.

### 2. Siga a mesma solicitação no Langfuse e no Jaeger

No Langfuse (`http://localhost:3000`), abra **Traces** e encontre a execução pelo horário, entrada ou `request_id`. Leia geração, ferramenta, argumentos, resposta e duração. No Jaeger (`http://localhost:16686`), procure o serviço `agente-suporte` e abra a trace correspondente; o atributo `request.id` liga as telas. Os traces respondem “o que aconteceu nesta solicitação?”.

### 3. Compare uma execução com a visão de conjunto

Abra `http://localhost:3001` e entre com `admin` / `admin`. O dashboard **Agente — operação e ferramentas** já vem provisionado. Envie mais uma solicitação pela API e aguarde pelo menos dois ciclos de coleta do Prometheus (intervalo de 5 segundos). Observe volume, p95 da API, chamadas por ferramenta e p95 por ferramenta.

`http://localhost:9093` abre a interface do Prometheus; `http://localhost:8000/metrics` mostra os valores expostos pela API. Em Prometheus, use a série `agent_tool_calls_total` para verificar volume e `agent_tool_duration_seconds_bucket` para calcular percentis. O `request_id` fica nos traces, não nos rótulos das métricas: IDs únicos como labels criariam séries demais.

### 4. Gere uma lentidão e investigue

Envie outra solicitação por `POST /chat` no Swagger com o cenário didático:

```json
{
  "mensagem": "Use buscar_artigo com o termo senha e explique como redefinir minha senha.",
  "cenario": "lentidao_ferramenta"
}
```

Confira se `trajectory` inclui `buscar_artigo`. A chamada recebe 2,5 segundos de espera. No Jaeger, abra o novo `trace_id` e procure `demo.injected_latency` no span `tool.buscar_artigo`. No Grafana, compare os percentis da API e da ferramenta. Uma única chamada lenta pode ter pouco efeito no p95.

### 5. Confirme a recuperação

Em **Examples**, volte a **Buscar o artigo de senha** e execute o pedido sem `cenario`. Compare as três durações no Jaeger. O último span já pode ter voltado ao normal enquanto o p95 ainda considera a execução lenta na janela de cinco minutos.

### O que o dashboard mede

- `agent_requests_total`: quantidade de solicitações por classe HTTP.
- `agent_request_duration_seconds`: duração da requisição, incluindo percentis.
- `agent_tool_calls_total`: volume de chamadas por ferramenta e resultado.
- `agent_tool_duration_seconds`: duração observada por ferramenta.

As métricas usam rótulos de baixa cardinalidade (`tool`, `status_class`, `status`). Elas servem para comparar tendências, não para guardar textos ou identificar uma solicitação específica. O conteúdo, os argumentos e a correlação por `request_id` continuam nos traces.

A Parte 3 usa uma execução observada para criar casos de regressão e decidir se uma mudança pode ser publicada.

Para parar a stack: `docker compose down`. Para apagar os dados locais dos serviços: `docker compose down -v`.
