# Projeto — Parte 1

API local com um agente determinístico e ferramentas simuladas. O Docker Compose sobe a API e o Jaeger; nenhum modelo remoto, conta ou chave é necessário.

## Iniciar

```bash
docker compose up --build
```

- API: `http://localhost:8000`
- OpenAPI: `http://localhost:8000/docs`
- Health check: `http://localhost:8000/health`
- Jaeger: `http://localhost:16686`

## Exemplos

Consulta com trajetória normal:

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"mensagem":"Onde está o pedido PED-1042?"}'
```

Reprodução de busca redundante:

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"mensagem":"Estou com erro na senha","cenario":"repetir_busca"}'
```

Consulta de pedido inexistente para observar erro de ferramenta:

```bash
curl -i -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"mensagem":"Onde está o pedido PED-9999?"}'
```

PowerShell: use `Invoke-RestMethod -Method Post -Uri http://localhost:8000/chat -ContentType 'application/json' -Body '{"mensagem":"Onde está o pedido PED-1042?"}'`.

## Parar

```bash
docker compose down
```

Use `docker compose down -v` para também remover volumes adicionados em partes futuras.

## Estrutura

- `app/main.py`: API e span da requisição.
- `app/agent.py`: decisão e trajetória do agente.
- `app/tools.py`: ferramentas de exemplo, cada uma instrumentada como span.
- `app/telemetry.py`: exportação OTLP para Jaeger.
- `docker-compose.yml`: API e backend local de traces.

Os dados deste laboratório são fictícios. A configuração de aula registra detalhes de argumentos e resultados para fins didáticos; não use essa política de captura em produção sem mascaramento e controle de acesso.
