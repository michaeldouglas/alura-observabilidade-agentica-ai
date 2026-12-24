# Projeto final — Parte 3: confiabilidade em produção

A Parte 3 fecha a evolução iniciada na Parte 1. O mesmo agente recebe uma solicitação, registra trace no Langfuse, exporta spans para Jaeger, expõe métricas para Prometheus/Grafana e usa execuções observadas para criar avaliações e proteger mudanças.

## 1. Suba o ambiente

Na pasta `parte-3-producao-confiabilidade/projeto`, copie `.env.example` para `.env`, preencha `OPENAI_API_KEY` e execute:

```powershell
Copy-Item .env.example .env
# Edite .env e informe OPENAI_API_KEY
docker compose up --build -d
```

O Compose inicia agente, Langfuse self-hosted e serviços de apoio, Jaeger, Prometheus e Grafana. Conta, projeto e chaves locais do Langfuse são inicializados automaticamente.

- API: `http://localhost:8000/docs`
- Langfuse: `http://localhost:3000` (aluno@curso.local / agentes-local-2026)
- Jaeger: `http://localhost:16686`
- Prometheus: `http://localhost:9093`
- Grafana: `http://localhost:3001` (admin / admin)

## 2. Gere e investigue um trace

No Swagger, abra `POST /chat`, clique **Try it out** e envie:

```json
{
  "mensagem": "Estou com erro no pagamento, preciso de ajuda."
}
```

Clique **Execute**. Copie `request_id` da resposta. No Langfuse, abra **Traces** e percorra entrada, geração, busca de artigo, abertura de chamado e resposta. No Jaeger, localize o mesmo `request.id`. No Grafana, confira o efeito nas métricas.

## 3. Guarde casos observados em um dataset Langfuse

O dataset do projeto versiona entradas e expectativas. Sincronize os casos para que o Langfuse possa executar e comparar o agente por item:

```powershell
docker compose run --build --rm --no-deps agente python -m app.langfuse_dataset
```

No Langfuse, abra **Datasets → agente-suporte-v1** e compare um item com `datasets/support-agent-v1.json`. Para transformar uma execução de produção em teste, use **Add to dataset** em um trace, revise a expectativa e normalize o item para os campos do dataset do curso.

## 4. Rode o mesmo agente como experimento

```powershell
docker compose run --rm --no-deps agente python -m app.langfuse_experiment
```

O comando executa sete casos usando GPT-6 Luna e sua `OPENAI_API_KEY`; pode consumir créditos. Em **Experiments → agente-suporte-baseline**, abra itens, traces e scores de conclusão, resposta, ferramentas, argumentos e eficiência. Compare com uma execução posterior para verificar o impacto de uma mudança.

## 5. Simule uma regressão e veja a consequência

Publique o caso controlado de busca duplicada como dataset separado e rode-o em modo mock:

```powershell
docker compose run --rm --no-deps agente python -m app.langfuse_dataset --source datasets/repeat-search-regression.json --name agente-suporte-regressoes
docker compose run --rm --no-deps agente python -m app.langfuse_experiment --dataset agente-suporte-regressoes --name regressao-busca-duplicada --mode mock
```

A resposta continua correta, mas `trajectory_efficiency` falha porque a ferramenta foi chamada duas vezes. Em seguida, rode o gate local do CI, também sem chamadas pagas:

```powershell
docker compose run --rm --no-deps -e AGENT_MODE=mock agente python -m app.evaluate
docker compose run --rm --no-deps -e AGENT_MODE=mock agente python -m pytest -q
```

O CI executa os mesmos critérios em push e pull request. O valor do conjunto de avaliação é impedir que uma correção de uma falha quebre um comportamento já observado e considerado correto.

Para parar a stack: `docker compose down`. Para remover também os dados locais: `docker compose down -v`.
