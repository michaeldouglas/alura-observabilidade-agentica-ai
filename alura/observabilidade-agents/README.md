# Observabilidade, Avaliação e Confiabilidade de Agentes de IA

Curso prático intermediário/avançado para a trilha de LLMOps da carreira de Engenharia de Agentes de IA. Um agente LangChain com OpenAI evolui em três partes: observabilidade das execuções, avaliação/regressão e operação confiável em produção.

## Percurso por branches

As branches são sequenciais. A Parte 2 inclui a Parte 1; a Parte 3 inclui as duas anteriores; main reúne o projeto final.

1. parte-1-observabilidade — agente LangChain/OpenAI, ferramentas, Langfuse self-hosted e tracing com OpenTelemetry/Jaeger.
2. parte-2-avaliacao-regressao — datasets, DeepEval, testes de trajetórias, Pytest e quality gate de CI.
3. parte-3-producao-confiabilidade — métricas, dashboards, alertas, custo/latência, privacidade e resposta a incidentes.

Cada pasta de parte contém uma apresentação aula.html, atividades e uma cópia executável do projeto daquele estágio. O README dentro de projeto traz instruções operacionais para subir e usar o laboratório. A pasta projeto na raiz também evolui em cada branch, permitindo acompanhar as alterações com Git.

## Pré-requisitos

- Docker Desktop com Compose v2 e Git.
- Python, APIs HTTP, LLMs e chamadas de ferramentas.
- Chave de API OpenAI para executar o agente ao vivo.
- Para o Langfuse self-hosted completo, recomenda-se 16 GiB de memória disponível. O Compose oficial executa sete serviços e baixa cerca de 980 MB de imagens.

## Início rápido

Na pasta projeto da Parte 1, copie .env.example para .env, configure OPENAI_API_KEY e execute:

    .\start.ps1

Na primeira execução, crie a organização, o projeto e as chaves de API no Langfuse local. Adicione as chaves ao .env e rode o script novamente. A apresentação aula.html da Parte 1 orienta a exploração; projeto/README.md reúne os comandos e detalhes operacionais.

Os testes e as avaliações offline usam modo mock determinístico. O caminho didático principal usa OpenAI; os secrets locais permanecem fora do Git.

## Projeto integrador

O agente de suporte usa ferramentas locais para buscar artigos, consultar pedidos fictícios e abrir chamados. A pessoa estudante acompanha sua evolução por branches e investiga execuções no Langfuse, adiciona avaliações automatizadas e opera o sistema com métricas, alertas e controles de segurança.

