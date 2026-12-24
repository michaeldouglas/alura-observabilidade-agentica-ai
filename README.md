# Observabilidade e monitoramento para Agentic AI

O curso acompanha a evolução de um agente de suporte em Python com LangChain e OpenAI. Cada pasta contém uma versão completa do agente e sua apresentação.

## Etapas disponíveis

- [Parte 1 · Observabilidade](parte-1-observabilidade/aula.html) — Consulte o pedido PED-1042. Confira os argumentos e a resposta no Langfuse e acompanhe os tempos no Jaeger. [Guia do projeto](parte-1-observabilidade/projeto/README.md)
- [Parte 2 · Métricas e latência](parte-2-avaliacao-regressao/aula.html) — Repita a busca de um artigo com e sem atraso. Compare as métricas do Prometheus no Grafana e localize a espera no trace. [Guia do projeto](parte-2-avaliacao-regressao/projeto/README.md)
- [Parte 3 · Confiabilidade em produção](parte-3-producao-confiabilidade/aula.html) — Investigue um alerta, avalie os casos no Langfuse e verifique regressões antes de publicar uma mudança. [Guia do projeto](parte-3-producao-confiabilidade/projeto/README.md)

## Como executar a Parte 3

1. Abra `parte-3-producao-confiabilidade/aula.html` no navegador para acompanhar a aula.
2. No terminal, entre em `parte-3-producao-confiabilidade/projeto`.
3. Se ainda não tiver um `.env` nessa pasta, copie `.env.example` para `.env`. Preencha apenas `OPENAI_API_KEY`.
4. Com o Docker em execução, inicie os serviços.

```sh
docker compose up --build -d
```

Abra o [Swagger](http://localhost:8000/docs), expanda `POST /chat` e clique em **Try it out**. Escolha **Buscar o artigo de senha** e clique em **Execute**. As chamadas reais à OpenAI podem consumir créditos.

- [Langfuse](http://localhost:3000) — abra **Agente de Suporte → Tracing** com `aluno@curso.local` e `agentes-local-2026`.
- [Jaeger](http://localhost:16686) — procure o `trace_id` devolvido pela API.
- [Grafana](http://localhost:3001) — entre com `admin` / `admin` e abra **Curso de agentes → Agente de suporte — SLOs e custos**.
- [Prometheus](http://localhost:9093/alerts) — acompanhe o estado das regras de alerta.

Use as credenciais de demonstração apenas no ambiente local. Para encerrar os serviços, execute `docker compose down` na mesma pasta.

Para rever outra parte, pare primeiro os serviços da etapa atual. As versões usam as mesmas portas.
