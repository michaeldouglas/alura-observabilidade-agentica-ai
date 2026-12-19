# Projeto — Parte 1: agente instrumentado

Agente de suporte em Python, LangChain e OpenAI com ferramentas para consultar pedidos fictícios, buscar artigos e abrir chamados. Langfuse é executado localmente com Docker Compose e recebe os traces de agente, modelo e ferramentas. Jaeger recebe os spans HTTP instrumentados com OpenTelemetry.

## Pré-requisitos

- Docker Desktop atualizado, com Compose v2, Git e PowerShell 7.
- Chave de API da OpenAI.
- Recomenda-se pelo menos 16 GiB de memória disponível para o Compose completo do Langfuse. O Compose oficial baixa cerca de 980 MB de imagens.

## Iniciar

Na pasta deste projeto, copie '.env.example' para '.env', preencha 'OPENAI_API_KEY' e execute:

    .\start.ps1

O script baixa o arquivo Docker Compose oficial do Langfuse v4.101.0, cria segredos locais aleatórios e inicia Langfuse, Jaeger e agente. O runtime compartilhado fica em .runtime/ na raiz do curso; as chaves do agente ficam no .env local, ignorado pelo Git.

Na primeira inicialização, crie uma conta no Langfuse em http://localhost:3000, crie uma organização e um projeto e copie as chaves de 'Project Settings > API Keys' para 'LANGFUSE_PUBLIC_KEY' e 'LANGFUSE_SECRET_KEY' no '.env'. Rode '.\start.ps1' novamente para habilitar o envio dos traces do agente.

## Executar uma solicitação

    Invoke-RestMethod -Method Post -Uri http://localhost:8000/chat -ContentType 'application/json' -Body '{"mensagem":"Onde está o pedido PED-1042? Verifique e explique o status."}'

O agente decide quando chamar as ferramentas. Experimente também: “Qual orientação para redefinir minha senha?”, “Meu pagamento falhou, abra um chamado” e um código de pedido inexistente. As ferramentas consultam dados fictícios.

## Interfaces

- Agente: http://localhost:8000/docs
- Langfuse: http://localhost:3000
- Jaeger: http://localhost:16686

Em Langfuse, filtre pelo nome 'agente-suporte' e inspecione geração, ferramentas, argumentos e resultados. Correlacione a solicitação no Langfuse e os spans HTTP no Jaeger pelo campo request_id retornado pela API e registrado como atributo/span metadata.

## Modos para avaliações reproduzíveis

O modo padrão é 'AGENT_MODE=openai' e usa a chave OpenAI. Para testes automatizados e avaliações determinísticas, altere localmente para 'AGENT_MODE=mock'. Esse modo não chama um LLM e permite reproduzir uma busca duplicada com o campo 'cenario' igual a 'repetir_busca'.

## Parar

    .\start.ps1 -Down

Isso preserva os dados do Langfuse. Use '.\start.ps1 -Down -RemoveVolumes' para também apagar os volumes locais. A instalação self-hosted é destinada a desenvolvimento e estudo; não configura alta disponibilidade, backups ou segurança de produção.

## Avaliação e regressões (Parte 2)

O quality gate é determinístico e não usa a chave OpenAI. Inicie os serviços com .\start.ps1 e depois execute:

    .\start.ps1 -Evaluate

Para rodar os testes Pytest, use:

    .\start.ps1 -Test

O avaliador salva o relatório em reports/latest.json. O modo mock permite executar o dataset e o CI sem chamadas pagas. As trajetórias reais continuam visíveis no Langfuse quando o agente está em modo OpenAI.

## Evolução para a Parte 3

Na branch parte-3-producao-confiabilidade, o mesmo projeto acrescenta Prometheus, Grafana, alertas, custo/latência, mascaramento e exercícios de incidente. Use o guia da pasta parte-3-producao-confiabilidade para essa etapa.
