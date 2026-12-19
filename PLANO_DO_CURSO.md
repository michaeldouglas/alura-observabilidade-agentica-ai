# Plano do curso

## Observabilidade, Avaliação e Confiabilidade de Agentes de IA

Curso intermediário e avançado, construído como uma sequência de três partes sobre o mesmo agente. Cada parte acrescenta capacidades ao projeto e pode ser estudada no branch correspondente. A branch final contém o projeto completo e é integrada à `main`.

## Projeto integrador

Um agente de suporte técnico que consulta ferramentas simuladas, como busca na base de conhecimento, consulta de pedido e abertura de chamado. O projeto começa pequeno e observável; ao longo das partes, passa a ser avaliado, testado contra regressões e monitorado com indicadores operacionais.

Para facilitar a reprodução, o caminho principal usa serviços locais e dados fictícios, sem exigir chave de API. Integrações com provedores de modelos, LangSmith e avaliadores baseados em LLM ficam como opções configuráveis. Cada parte deve ter Docker Compose, dados de exemplo, `.env.example`, instruções curtas e um comando principal para subir a aplicação.

## Organização em branches

| Branch | Pasta adicionada | Resultado da etapa |
| --- | --- | --- |
| `parte-1-observabilidade` | `parte-1-observabilidade/` com `projeto/` executável | Agente instrumentado, traces navegáveis e diagnóstico de trajetórias |
| `parte-2-avaliacao-regressao` | `parte-2-avaliacao-regressao/` com a versão evoluída de `projeto/` | Dataset versionado, métricas, avaliações e gate automatizado de regressão |
| `parte-3-producao-confiabilidade` | `parte-3-producao-confiabilidade/` com o projeto final completo | Dashboards, alertas, controles de segurança e prática de incidente/recuperação |

As branches são cumulativas: a segunda parte parte da primeira e a terceira parte parte da segunda. Cada pasta de parte guarda uma cópia executável da aplicação naquele estágio. A pasta `projeto/` da raiz também evolui em cada branch. A integração final na `main` deixa as três versões, o projeto final e o histórico da evolução disponíveis.

## Parte 1 — Observabilidade de execuções agênticas

- Relação entre traces, runs, spans e contexto de correlação.
- Instrumentação de agente e ferramentas com OpenTelemetry; LangSmith como integração complementar.
- Inspeção de entradas, argumentos, resultados, erros e duração de cada ferramenta.
- Diagnóstico de loops, retries, roteamento incorreto e chamadas redundantes.
- Comparação de trajetórias saudáveis e problemáticas.
- Execução local dos serviços de exemplo com Docker Compose.

## Parte 2 — Avaliação e prevenção de regressões

- Dataset pequeno, versionado e representativo, com casos esperados, extremos e falhas conhecidas.
- Avaliação de resposta final, conclusão da tarefa, seleção de ferramenta, argumentos e eficiência da trajetória.
- Métricas determinísticas primeiro; rubricas e LLM-as-a-Judge opcionais, calibradas com referências humanas.
- Testes de ferramentas, etapas e trajetórias usando Pytest; DeepEval como ferramenta complementar.
- Comparação de prompts, modelos e versões do agente, com tolerância explícita à variabilidade.
- Quality gate reproduzível localmente e em CI.

## Parte 3 — Produção, desempenho, segurança e confiabilidade

- SLIs e SLOs de qualidade, latência e sucesso; p50/p95, tokens e custo por tarefa.
- Dashboards, alertas e amostragem de traces em uma configuração local simples.
- Triagem de degradações, correlação entre serviços e análise de causa raiz.
- Fallback, timeout, retry limitado e rollback.
- Proteção de dados observáveis: mascaramento, retenção e acesso; rastreabilidade de versões.
- Cenários de uso indevido de ferramentas e prompt injection, com revisão humana quando aplicável.
- Exercício de incidente: simular degradação, identificar a causa e validar a correção com o dataset da Parte 2.

## Critérios de facilidade de execução

- Um caminho principal por parte, iniciado com `docker compose up --build`.
- Sem credenciais obrigatórias para percorrer os exemplos essenciais.
- Configuração opcional por `.env`, com `.env.example` seguro e explicação de cada variável.
- Comandos de limpeza e instruções testadas em ambiente limpo, além do passo a passo de execução.
- README de cada parte com pré-requisitos, arquitetura, objetivo da atividade, execução e resultado esperado.

## Próximos entregáveis

1. Criar a estrutura comum do projeto e os guias de estudo em português.
2. Implementar e documentar a Parte 1 em sua branch.
3. Evoluir o mesmo projeto na Parte 2 e depois na Parte 3, preservando os comandos simples.
4. Conferir a sequência cumulativa e integrar a branch final em `main`.
