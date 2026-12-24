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

## 3. Compare as versões no Langfuse

Com os serviços ativos, execute na pasta `projeto` o comando abaixo. A comparação usa o agente simulado e não consome créditos da OpenAI.

```sh
docker compose run --rm --no-deps agente python -m app.compare
```

1. No [Langfuse](http://localhost:3000), abra **Datasets**. O conjunto `agente-suporte-v1` contém sete casos de referência. O conjunto `agente-suporte-regressoes` isola uma segunda tentativa de buscar o mesmo artigo na mesma conversa.
2. Em **Experiments**, abra `referencia-suporte` e examine o caso `ajuda_senha`. Ele espera uma única chamada a `buscar_artigo` com o termo `senha`.
3. Selecione `v1-busca-duplicada` em **Baseline** e `v2-busca-reutilizada` em **Compare**. Compare as notas de conteúdo e de eficiência.

| Evidência | v1 | v2 |
| --- | --- | --- |
| Buscas realizadas | 2 | 1 |
| Orientação ao usuário | Correta | Idêntica |
| Eficiência da trajetória | 0 | 1 |
| Resultado esperado | FAIL | PASS |

O comando verifica a referência, reproduz a falha intencional e confere a correção. A v2 guarda o último artigo apenas durante a requisição simulada. Cada nova conversa faz a própria busca. A abertura de chamados e o agente conectado à OpenAI seguem sem esse reaproveitamento.

### Como interpretar uma nota zero

Em `datasets/support-agent-v1.json`, o caso de senha exige os termos de `expected_answer_contains` e aceita uma das alternativas de `expected_answer_any`. Assim, “Esqueci minha senha” também passa. Essa verificação textual pode rejeitar outras formulações válidas ou aceitar uma resposta que contenha as palavras certas em outro contexto. Revise o trace antes de mudar o critério.

A conclusão da tarefa é um indicador simples. Uma recusa reconhecida ou uma resposta vazia conta como tarefa não concluída. Se a expectativa do caso era recusar, o critério de conclusão passa. A nota de argumentos compara a lista inteira de chamadas. Uma duplicação pode afetar a ordem, os argumentos e a eficiência ao mesmo tempo.

## 4. Verifique a mudança antes de publicar

O CI executa os sete casos de referência e a suíte de testes. Para repetir as verificações localmente, com o agente simulado, use os comandos abaixo.

```sh
docker compose run --rm --no-deps agente python -m app.evaluate
docker compose run --rm --no-deps -e AGENT_MODE=mock agente python -m pytest -q
```

O teste da correção conta as chamadas reais da ferramenta local em duas conversas independentes. Ele falha se o agente repetir a busca ou compartilhar o artigo entre conversas.

## 5. Experimento opcional com o modelo real

Depois da comparação, o conjunto de referência já está disponível. Para publicar os sete casos separadamente ou atualizar as expectativas depois de editar o JSON, rode `docker compose run --rm --no-deps agente python -m app.langfuse_dataset`.

O comando a seguir usa a chave da OpenAI e pode consumir créditos.

```sh
docker compose run --rm --no-deps agente python -m app.langfuse_experiment
```

Abra `agente-suporte-baseline` no Langfuse e investigue diferenças por caso. Repita com `--mode mock` para obter uma referência determinística. Antes de publicar uma mudança, confira a versão do prompt, os argumentos e a resposta. Depois, acompanhe os mesmos indicadores de latência e erro e compare com a versão anterior.

Para encerrar os serviços e preservar os dados locais, execute `docker compose down`.
