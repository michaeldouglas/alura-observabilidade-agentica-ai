from opentelemetry import trace

from .telemetry import tracer


ORDERS = {
    "PED-1042": {"status": "em transporte", "previsao": "amanhã"},
    "PED-2081": {"status": "entregue", "previsao": "entregue ontem"},
}

ARTICLES = {
    "senha": "Redefina sua senha pela opção 'Esqueci minha senha' na tela de acesso.",
    "entrega": "A previsão de entrega pode ser consultada pelo identificador do pedido.",
    "pagamento": "Pagamentos aprovados aparecem no histórico em até alguns minutos.",
}


def _record_tool(name: str, arguments: dict, operation):
    with tracer.start_as_current_span(f"tool.{name}") as span:
        span.set_attribute("agent.tool.name", name)
        span.set_attribute("agent.tool.arguments", str(arguments))
        span.add_event("tool.started")
        try:
            result = operation()
            span.set_attribute("agent.tool.status", "ok")
            span.add_event("tool.completed", {"tool.result": str(result)})
            return result
        except Exception as error:
            span.set_attribute("agent.tool.status", "error")
            span.record_exception(error)
            span.set_status(trace.Status(trace.StatusCode.ERROR, str(error)))
            raise


def buscar_artigo(termo: str) -> dict:
    def operation():
        key = next((key for key in ARTICLES if key in termo.lower()), "")
        if not key:
            return {"encontrado": False, "conteudo": "Nenhum artigo encontrado."}
        return {"encontrado": True, "conteudo": ARTICLES[key]}

    return _record_tool("buscar_artigo", {"termo": termo}, operation)


def consultar_pedido(codigo: str) -> dict:
    def operation():
        if codigo not in ORDERS:
            raise ValueError(f"Pedido {codigo} não encontrado")
        return {"codigo": codigo, **ORDERS[codigo]}

    return _record_tool("consultar_pedido", {"codigo": codigo}, operation)


def abrir_chamado(assunto: str) -> dict:
    return _record_tool(
        "abrir_chamado",
        {"assunto": assunto},
        lambda: {"protocolo": "CH-3001", "status": "aberto"},
    )
