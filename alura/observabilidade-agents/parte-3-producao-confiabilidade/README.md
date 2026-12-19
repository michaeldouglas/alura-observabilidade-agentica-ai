# Parte 3 — Produção, desempenho, segurança e confiabilidade

## Objetivo

Operar o agente com indicadores, investigar degradações e validar correções com traces e avaliações. Esta parte completa o mesmo agente LangChain/OpenAI, acrescentando Prometheus, Grafana, alertas, estimativas didáticas de custo, privacidade e uma barreira ilustrativa contra prompt injection.

## Subir o laboratório

Na pasta projeto, copie .env.example para .env, configure OPENAI_API_KEY e execute:

    .\start.ps1

Na primeira inicialização, crie uma conta e um projeto em Langfuse local (http://localhost:3000), adicione as chaves de projeto ao .env e execute novamente.

- API: http://localhost:8000/docs
- Langfuse: http://localhost:3000
- Grafana: http://localhost:3001
- Prometheus: http://localhost:9093
- Jaeger: http://localhost:16686

O dashboard é provisionado em Curso de agentes → Agente de suporte — SLOs e custos. Consulte o README dentro da pasta projeto para avaliações, cenários e limpeza.

## SLI, SLO e alertas

Use proporção de tarefas concluídas, latência de requisição p95 e erros de ferramenta como SLIs. As regras didáticas adotam meta de 95% de conclusão e p95 abaixo de 2 segundos. Ajuste metas e janelas ao risco e ao tráfego real.

O dashboard mostra p95, conclusão, chamadas e erros por ferramenta e custo aproximado. /metrics expõe séries Prometheus e /health verifica disponibilidade; ambos ficam fora dos contadores de negócio.

## Exercício de incidente: latência alta

1. Registre a linha de base do p95 no dashboard.
2. Faça várias consultas e envie o campo cenario igual a lentidao_ferramenta no corpo. O exemplo adiciona 2,5 segundos antes da execução do agente.
3. Observe a latência no Prometheus/Grafana e aguarde a regra LatenciaP95AcimaDoSLO entrar em estado firing.
4. Correlacione a requisição em Langfuse e Jaeger usando request_id; inspecione o evento demo.injected_latency no span agent.run.
5. Remova o cenário de degradação e repita as chamadas.
6. Execute .\start.ps1 -Evaluate e .\start.ps1 -Test para validar a correção e evitar regressões.
7. Registre impacto, detecção, causa, mitigação e um novo caso para o dataset.

## Privacidade, segurança e auditoria

- A instrumentação OpenTelemetry mascara e-mails, códigos de pedido e telefones nos atributos, resultados de ferramentas e erros.
- O middleware FastAPI não captura corpos HTTP; ele registra métricas, duração e código de resposta.
- A tentativa didática de prompt injection é bloqueada antes de executar ferramentas e marcada no span.
- Versão de agente e prompt são registradas nos metadados da execução.
- Esta etapa mascara os atributos OpenTelemetry. A captura de IO do callback Langfuse é configurada separadamente; não use dados reais até aplicar e verificar uma política de mascaramento para esse destino.
- Jaeger guarda traces em memória; Prometheus mantém séries por sete dias; Grafana usa volume local. Esses padrões não definem retenção de produção.

## Custos e limites

Tokens aproximados por caracteres e tarifa sintética servem somente para comparar trajetórias. Eles não representam consumo nem faturamento da OpenAI. Em produção, use dados de uso do provedor, amostragem, política de retenção, backups e controle de acesso apropriados.

O Compose do Langfuse é destinado a desenvolvimento local e estudo, sem alta disponibilidade ou backups. Recomenda-se 16 GiB de memória disponível.

## Resultado esperado

A pessoa estudante consegue detectar degradações com SLI/SLO, percorrer traces até a etapa responsável, proteger os dados observáveis e usar os incidentes para alimentar o ciclo de avaliação.
