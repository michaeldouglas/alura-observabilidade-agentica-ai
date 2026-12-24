# Observabilidade e monitoramento para Agentic AI

O curso acompanha a evolução de um agente de suporte em Python com LangChain e OpenAI. Cada pasta contém uma versão completa do agente e sua apresentação.

## Etapas disponíveis

- [Parte 1 · Observabilidade](parte-1-observabilidade/aula.html) — Consulte o pedido PED-1042. Confira os argumentos e a resposta no Langfuse e acompanhe os tempos no Jaeger. [Guia do projeto](parte-1-observabilidade/projeto/README.md)

## Como executar a Parte 1

1. Abra `parte-1-observabilidade/aula.html` no navegador para acompanhar a aula.
2. No terminal, entre em `parte-1-observabilidade/projeto`.
3. Se ainda não tiver um `.env` nessa pasta, copie `.env.example` para `.env`. Preencha apenas `OPENAI_API_KEY`.
4. Com o Docker em execução, inicie os serviços.

```sh
docker compose up --build -d
```

Abra o [Swagger](http://localhost:8000/docs), expanda `POST /chat` e clique em **Try it out**. Escolha **Consultar um pedido** e clique em **Execute**. As chamadas reais à OpenAI podem consumir créditos.

- [Langfuse](http://localhost:3000) — abra **Agente de Suporte → Tracing** com `aluno@curso.local` e `agentes-local-2026`.
- [Jaeger](http://localhost:16686) — procure o `trace_id` devolvido pela API.

Use as credenciais de demonstração apenas no ambiente local. Para encerrar os serviços, execute `docker compose down` na mesma pasta.
