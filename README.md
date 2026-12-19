# Observabilidade e monitoramento para Agentic AI

A Parte 3 fecha a trilha com o projeto integrado: o agente Python/LangChain com GPT-6 Luna, observabilidade no Langfuse e Jaeger, avaliação automatizada, Prometheus, Grafana e mecanismos de confiabilidade.

## Início rápido

Na pasta `parte-3-producao-confiabilidade/projeto`, copie `.env.example` para `.env`, informe somente `OPENAI_API_KEY` e execute `docker compose up --build -d`. O próprio Compose inicia todos os serviços, incluindo Grafana, Prometheus, Langfuse self-hosted, os serviços de apoio do Langfuse, Jaeger e a API.

O Langfuse provisiona a conta, organização, projeto e chaves locais durante a inicialização. Não é necessário editar outros arquivos de ambiente nem rodar scripts externos.

O projeto integrado final está em `parte-3-producao-confiabilidade/projeto/`; essa mesma pasta é a base que chega a `main`.

- API: `http://localhost:8000/docs`
- Langfuse: `http://localhost:3000`
- Jaeger: `http://localhost:16686`
- Prometheus: `http://localhost:9093`
- Grafana: `http://localhost:3001` (admin / admin)

Para avaliar e executar Pytest sem chamadas pagas à OpenAI, use os comandos descritos em `parte-3-producao-confiabilidade/projeto/README.md`. Para parar a stack, execute `docker compose down`; acrescente `-v` para apagar os dados locais.
