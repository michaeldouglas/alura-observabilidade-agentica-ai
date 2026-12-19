# Observabilidade, Avaliação e Confiabilidade de Agentes de IA

Curso prático intermediário/avançado para a trilha de LLMOps da carreira de Engenharia de Agentes de IA. Um agente LangChain com OpenAI evolui em três partes: observabilidade das execuções, avaliação/regressão e operação confiável em produção.

## Percurso por branches

As branches são sequenciais. A Parte 2 inclui a Parte 1; a Parte 3 inclui as duas anteriores; main reúne o projeto final.

1. [Parte 1](parte-1-observabilidade/README.md) — agente LangChain/OpenAI, ferramentas, Langfuse self-hosted e tracing com OpenTelemetry/Jaeger.
2. [Parte 2](parte-2-avaliacao-regressao/README.md) — dataset, DeepEval, testes de trajetórias, Pytest e quality gate de CI.
3. [Parte 3](parte-3-producao-confiabilidade/README.md) — métricas, dashboards, alertas, custo/latência, privacidade e resposta a incidentes.

Cada pasta de parte contém guia, atividades e uma cópia executável daquele estágio. A pasta projeto na raiz acompanha o código em evolução na branch.

## Pré-requisitos

- Docker Desktop com Compose v2, Git e PowerShell.
- Familiaridade com Python, APIs HTTP, LLMs e chamadas de ferramentas.
- Chave OpenAI para executar o agente ao vivo.
- Recomenda-se 16 GiB de memória livre para o Langfuse self-hosted completo; ele inicia sete serviços e baixa cerca de 980 MB de imagens.

## Início rápido

Na pasta projeto da Parte 3, copie .env.example para .env, configure OPENAI_API_KEY e execute:

    .\start.ps1

Na primeira inicialização, crie a organização, o projeto e as chaves de API no Langfuse local. Adicione as chaves ao .env e rode o script novamente. Acesse Langfuse em http://localhost:3000, Grafana em http://localhost:3001, Prometheus em http://localhost:9093 e Jaeger em http://localhost:16686.

Avaliações offline, Pytest e CI usam modo mock determinístico; o agente ao vivo usa OpenAI. Os segredos permanecem em arquivos locais ignorados pelo Git.

## Projeto integrador

O agente de suporte usa ferramentas locais para buscar artigos, consultar pedidos fictícios e abrir chamados. A pessoa estudante acompanha sua evolução nas branches, investiga execuções no Langfuse, adiciona avaliações automatizadas e opera o sistema com métricas, alertas e controles de segurança.

Consulte PLANO_DO_CURSO.md para objetivos e resultados esperados.
