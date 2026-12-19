# Projeto — Parte 1: agente instrumentado

Agente de suporte em Python, LangChain e OpenAI com ferramentas para consultar pedidos fictícios, buscar artigos e abrir chamados. A stack local reúne o agente, Langfuse self-hosted e Jaeger.

## Iniciar

Pré-requisitos: Docker Desktop atualizado com Docker Compose v2.20.3 ou superior, pelo menos 16 GiB de memória disponível e uma chave de API da OpenAI.

Na pasta `parte-1-observabilidade/projeto`, copie `.env.example` para `.env`, preencha apenas `OPENAI_API_KEY` e suba tudo com um comando:

```powershell
Copy-Item .env.example .env
# Edite .env e informe OPENAI_API_KEY
docker compose up --build -d
```

O Compose inicia automaticamente a API, o Langfuse self-hosted (com Postgres, ClickHouse, Redis e MinIO) e o Jaeger. Na primeira inicialização, o Langfuse cria a organização, o projeto, as chaves e o usuário local de demonstração. A interface pode levar alguns minutos para ficar pronta.

Acesso local ao Langfuse: `http://localhost:3000`, usuário `aluno@curso.local`, senha `agentes-local-2026`. Essas credenciais fixas são somente para este laboratório local.

## Experimentar o agente

- API: `http://localhost:8000/docs`
- Langfuse: `http://localhost:3000`
- Jaeger: `http://localhost:16686`

Envie uma mensagem pela documentação da API, por exemplo: “Onde está o pedido PED-1042? Verifique e explique o status.” O agente pode consultar pedidos, buscar artigos ou abrir chamados. Os dados são fictícios.

No Langfuse, filtre pelo nome `agente-suporte` e inspecione a geração, ferramentas, argumentos e resultados. Correlacione a solicitação com os spans HTTP do Jaeger usando o `request_id` devolvido pela API.

## Parar

```powershell
docker compose down
```

Para apagar também os dados locais do Langfuse, acrescente `-v`: `docker compose down -v`. Este ambiente é voltado a estudo e desenvolvimento local.
