# Parte 2 — Avaliação e prevenção de regressões

## Objetivo

Transformar execuções do agente em critérios repetíveis. A aplicação evolui com dataset versionado, avaliação determinística de respostas e trajetórias, testes Pytest e gate de CI.

## O que será avaliado

- Conclusão da tarefa, inclusive quando a resposta correta é pedir um dado ausente.
- Conteúdo obrigatório da resposta.
- Seleção e ordem das ferramentas.
- Correção dos argumentos enviados às ferramentas.
- Eficiência da trajetória, incluindo chamadas duplicadas.

Os casos e resultados esperados ficam em projeto/datasets/support-agent-v1.json. Revise exemplos antes de acrescentar traces reais e anonimize os dados.

## Executar

Na pasta projeto, copie .env.example para .env. Configure OPENAI_API_KEY se também quiser executar o agente ao vivo. Para subir a stack:

    .\start.ps1

O gate e os testes são mock/determinísticos e não usam chave OpenAI:

    .\start.ps1 -Evaluate
    .\start.ps1 -Test

O relatório fica em reports/latest.json e o gate falha quando qualquer caso crítico falha. O workflow do GitHub Actions executa os mesmos comandos de avaliação e testes no modo mock.

## Atividades

1. Adicione um caso de ferramenta inexistente e escreva primeiro o comportamento esperado.
2. Reproduza uma consulta duplicada e observe a dimensão de eficiência falhar.
3. Altere temporariamente o argumento de consultar_pedido e descubra quais dimensões identificam a regressão.
4. Inclua um caso extremo e justifique sua relevância para o risco do produto.
5. Explique por que pedir um identificador que falta pode contar como tarefa concluída, mesmo sem uma chamada de ferramenta.
6. Compare a avaliação local com o relatório do workflow de CI.
7. Use AVALIADORES_OPCIONAIS.md para uma extensão com métricas DeepEval e organização de experimentos no LangSmith.

## Avaliações semânticas

O gate obrigatório usa regras determinísticas para ser reproduzível. Para relevância, fidelidade e tom, crie uma rubrica com exemplos positivos, negativos e limítrofes, compare as notas de LLM-as-a-Judge com referências humanas e examine divergências. Não bloqueie publicações com uma nota subjetiva antes de validar sua estabilidade, custo e fallback.

DeepEval complementa as verificações de contrato com métricas de agentes, como correção de ferramenta, argumentos e conclusão da tarefa. LangSmith pode organizar datasets, traces e experimentos. AVALIADORES_OPCIONAIS.md contém um exemplo e orientações para calibração.

## Resultado esperado

A pessoa estudante consegue reproduzir uma regressão, identificar a dimensão que falhou e configurar critérios explícitos de qualidade para publicação.
