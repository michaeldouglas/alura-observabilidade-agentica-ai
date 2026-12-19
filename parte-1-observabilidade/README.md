# Parte 1 — Observabilidade de execuções agênticas

## Objetivo

Instrumentar um agente que usa ferramentas, seguir uma execução de ponta a ponta e explicar por que uma trajetória ficou lenta, repetitiva ou falhou.

## Conceitos desta parte

- Trace, span e contexto de correlação.
- Spans de servidor, agente e ferramenta, com atributos e eventos.
- Inspeção de argumentos, resultados, erros e duração no Jaeger.
- Trajetórias corretas, chamadas redundantes e execução com erro.
- Limites de privacidade ao decidir o que registrar.

## Subir o laboratório

Na pasta `parte-1-observabilidade/projeto/`:

```bash
cd projeto
docker compose up --build
```

Espere a API ficar disponível em `http://localhost:8000/health`. Abra o Jaeger em `http://localhost:16686`. Para gerar uma execução:

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"mensagem":"Onde está o pedido PED-1042?"}'
```

No Jaeger, escolha o serviço `agente-suporte` e abra o trace criado. A API também devolve o `trace_id` para localizar a execução. Para reproduzir uma chamada redundante, envie `"cenario":"repetir_busca"` no mesmo JSON.

Para parar o laboratório, use `docker compose down`. Os traces desta configuração de aula ficam em memória no Jaeger e somem quando o contêiner é removido.

## Atividades

1. Compare os spans da requisição HTTP, do agente e de cada ferramenta. Desenhe a hierarquia e explique a relação pai/filho.
2. Compare a trajetória de consulta do pedido com `repetir_busca`. Identifique a chamada duplicada e estime o custo operacional que ela adicionaria em um agente real.
3. Faça uma chamada com um identificador de pedido inexistente. Localize o span que falhou e diferencie erro da ferramenta de erro HTTP.
4. Adicione uma ferramenta simulada e crie um span com nome estável, argumentos úteis e um evento de resultado.
5. Proponha campos que devem ser mascarados antes da exportação de traces. A política será aplicada na Parte 3.

## LangSmith e OpenTelemetry

O laboratório usa instrumentação manual com OpenTelemetry para tornar a estrutura dos spans explícita. LangSmith pode ser adicionado como destino complementar para aplicações que usam seu ecossistema; configure as credenciais localmente e nunca as inclua em commits. A evolução de bibliotecas e o registro de datasets serão retomados na Parte 2.

## Resultado esperado

Ao terminar, você consegue reconstruir uma trajetória, encontrar a ferramenta responsável por uma falha e apontar uma chamada redundante com evidência no trace.
