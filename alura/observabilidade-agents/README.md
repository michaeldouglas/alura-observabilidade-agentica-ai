# Observabilidade, Avaliação e Confiabilidade de Agentes de IA

Curso prático para pessoas desenvolvedoras intermediárias e avançadas. O mesmo agente de suporte técnico evolui em três partes: primeiro observamos as execuções, depois medimos qualidade e regressões, e por fim operamos o sistema com indicadores e controles de confiabilidade.

## Percurso por branches

As branches são cumulativas. A branch da Parte 2 já contém a Parte 1; a da Parte 3 contém as duas anteriores. Ao final, `main` reúne o curso completo.

1. `parte-1-observabilidade` — agente instrumentado, traces e investigação de trajetórias.
2. `parte-2-avaliacao-regressao` — dataset, avaliadores, testes e quality gate de CI.
3. `parte-3-producao-confiabilidade` — métricas, dashboards, alertas, privacidade e resposta a incidentes.

Cada pasta de parte contém o guia, atividades e uma cópia executável do projeto naquele estágio (`parte-N/projeto/`). A pasta `projeto/` na raiz também evolui junto com a branch atual; as cópias por parte permitem comparar e executar cada estágio mesmo depois de chegar à `main`.

## Pré-requisitos

- Docker Desktop com Docker Compose v2.
- Git para acompanhar a evolução das branches.
- Familiaridade com Python, APIs HTTP, LLMs e chamadas de ferramentas.

Os exemplos essenciais usam respostas e ferramentas simuladas. Nenhuma chave de API é necessária para subir o agente e acompanhar os traces. LangSmith, provedores de modelos e avaliação LLM-as-a-Judge são extensões opcionais.

## Início rápido

Na branch de uma parte, entre na pasta `parte-N/projeto/` correspondente e execute o comando descrito no README daquela etapa. O fluxo principal é:

```bash
docker compose up --build
```

Os guias mostram chamadas de exemplo, telas esperadas e como parar/remover os serviços. Cada pasta inclui seus próprios fontes, dependências e `docker-compose.yml`; não é necessário copiar arquivos entre as partes.

## Projeto integrador

O agente simula um serviço de suporte, com ferramentas locais para buscar artigos, consultar pedidos fictícios e abrir chamados. Os exemplos incluem execuções corretas e cenários de falha reproduzíveis, para que avaliação e monitoramento tenham resultados previsíveis.

Consulte [PLANO_DO_CURSO.md](PLANO_DO_CURSO.md) para objetivos e resultados esperados de cada parte.
