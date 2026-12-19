# Observabilidade, Avaliação e Confiabilidade de Agentes de IA

Curso prático intermediário/avançado da trilha de LLMOps da carreira de Engenharia de Agentes de IA. Um agente Python com LangChain e OpenAI evolui em três partes, do primeiro trace à operação confiável.

## Percurso do curso

As branches são sequenciais. A Parte 2 incorpora a Parte 1; a Parte 3 incorpora as duas anteriores; `main` reúne o projeto final.

1. [Parte 1 — Observabilidade](parte-1-observabilidade/aula.html): agente, ferramentas, Langfuse self-hosted e tracing com OpenTelemetry/Jaeger.
2. [Parte 2 — Avaliação e regressão](parte-2-avaliacao-regressao/aula.html): dataset, testes de trajetórias, Pytest e quality gate de CI.
3. [Parte 3 — Produção e confiabilidade](parte-3-producao-confiabilidade/aula.html): métricas, dashboards, alertas, custo, latência, privacidade e incidentes.

Cada apresentação explica a arquitetura, orienta a construção e configuração do estágio, percorre a implementação pronta e fecha com uma demonstração integrada. Os READMEs dentro de `projeto/` mantêm os comandos e detalhes operacionais do laboratório.

## Pré-requisitos

- Docker Desktop com Compose v2, Git e PowerShell 7.
- Familiaridade com Python, APIs HTTP, LLMs e chamadas de ferramentas.
- Chave OpenAI para executar o agente ao vivo.
- Recomenda-se 16 GiB de memória livre para o Langfuse self-hosted completo; ele inicia sete serviços e baixa aproximadamente 980 MB de imagens.

## Início rápido

Na pasta `projeto` da Parte 3, copie `.env.example` para `.env`, configure `OPENAI_API_KEY` e execute:

    .\start.ps1

Na primeira inicialização, crie organização e projeto no Langfuse local, copie as chaves de API para `.env` e execute novamente. As interfaces são Langfuse em `http://localhost:3000`, Grafana em `http://localhost:3001`, Prometheus em `http://localhost:9093` e Jaeger em `http://localhost:16686`.

Avaliações offline, Pytest e CI usam modo mock determinístico; a execução ao vivo usa OpenAI. Os segredos ficam em arquivos locais ignorados pelo Git.

## Projeto integrador

O agente de suporte usa ferramentas locais para buscar artigos, consultar pedidos fictícios e abrir chamados. A pessoa estudante acompanha sua evolução nas branches, investiga execuções no Langfuse, acrescenta avaliações automatizadas e opera o sistema com métricas, alertas e controles de segurança.
