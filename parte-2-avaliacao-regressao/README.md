# Parte 2 — Avaliação e prevenção de regressões

## Objetivo

Transformar exemplos de execução em critérios repetíveis. Nesta etapa, o agente ganha um dataset versionado, avaliação determinística de respostas e trajetórias, testes Pytest e um gate executado em CI.

## O que será avaliado

- Conclusão da tarefa, inclusive quando a resposta correta é pedir um dado que falta.
- Conteúdo obrigatório da resposta final.
- Seleção e sequência de ferramentas.
- Correção dos argumentos enviados às ferramentas.
- Eficiência da trajetória, detectando chamadas duplicadas.

As regras e resultados esperados estão em `projeto/datasets/support-agent-v1.json`. O conjunto é pequeno para ser lido e revisado por uma pessoa; casos reais de incidentes devem ser anonimizados antes de serem adicionados.

## Executar localmente

Na pasta `parte-2-avaliacao-regressao/projeto/`:

```bash
docker compose up --build -d
docker compose exec agente python -m app.evaluate
docker compose exec agente python -m pytest -q
docker compose down
```

O avaliador imprime resultados por caso e gera `reports/latest.json`. A publicação é bloqueada se algum caso falhar. A mesma pasta contém a API e o Jaeger para você inspecionar os traces gerados durante a avaliação.

## Atividades

1. Adicione um caso para uma ferramenta inexistente e escreva primeiro o comportamento esperado.
2. Faça o agente repetir a consulta de artigo. Observe a falha do avaliador de trajetória, mesmo quando a resposta final continua correta.
3. Altere temporariamente o argumento de `consultar_pedido` para um valor errado e veja qual dimensão falha.
4. Inclua um caso extremo e justifique sua importância para o risco do produto.
5. Discuta por que o pedido de um código ausente pode contar como tarefa concluída do ponto de vista conversacional, embora nenhuma ferramenta tenha sido chamada.
6. Abra a execução da suíte na aba Actions e identifique o quality gate.

## Avaliações determinísticas e LLM-as-a-Judge

O gate obrigatório usa regras determinísticas, sem chave de API: isso dá resultados reproduzíveis no laptop e na CI. Para critérios semânticos como relevância, fidelidade e tom, adicione um avaliador LLM em uma etapa separada. Defina uma rubrica com exemplos positivos, negativos e limítrofes; compare as notas do juiz com uma amostra rotulada por pessoas e revise os desacordos antes de confiar na pontuação. Não transforme uma nota subjetiva em bloqueio de publicação sem validar estabilidade, custo e política de fallback.

LangSmith pode organizar datasets, comparar experimentos e conectar avaliações offline e online. DeepEval oferece métricas de agentes para conclusão da tarefa, eficiência da trajetória, seleção de ferramenta e argumentos. Ambos são complementares ao conjunto Pytest determinístico deste laboratório; seus avaliadores com modelo são opcionais e podem envolver custo e envio de dados a um provedor.

## Resultado esperado

Ao terminar, você consegue reproduzir uma regressão, localizar a dimensão que falhou e configurar um critério explícito para impedir sua publicação.
