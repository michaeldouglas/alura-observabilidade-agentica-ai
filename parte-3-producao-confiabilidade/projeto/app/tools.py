import json
import re
import time

from opentelemetry import trace

from .telemetry import tracer


class PedidoNaoEncontrado(ValueError):
    """O código consultado não consta na base de pedidos."""


ORDERS = {
    "PED-1042": {"status": "em transporte", "previsao": "amanhã"},
    "PED-2081": {"status": "entregue", "previsao": "entregue ontem"},
}

ARTICLES = {
    "senha": "Redefina sua senha pela opção 'Esqueci minha senha' na tela de acesso.",
    "entrega": "A previsão de entrega pode ser consultada pelo identificador do pedido.",
    "pagamento": "Pagamentos aprovados aparecem no histórico em até alguns minutos.",
}


def _mask(value):
    if isinstance(value, dict):
        return {key: _mask(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_mask(item) for item in value]
    if not isinstance(value, str):
        return value
    value = re.sub(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", "[EMAIL]", value)
    value = re.sub(r"PED-\d+", "PED-[REDACTED]", value, flags=re.IGNORECASE)
    value = re.sub(r"(?<!\d)(?:\+?\d[\d .()-]{7,}\d)(?!\d)", "[PHONE]", value)
    return value


def _record_tool(name: str, arguments: dict, operation):
    from .metrics import TOOL_CALLS, TOOL_DURATION

    with tracer.start_as_current_span(f"tool.{name}", record_exception=False) as span:
        span.set_attribute("agent.tool.name", name)
        span.set_attribute(
            "agent.tool.arguments", json.dumps(_mask(arguments), ensure_ascii=False)
        )
        span.add_event("tool.started")
        started_at = time.perf_counter()
        try:
            result = operation()
            TOOL_CALLS.labels(tool=name, status="ok").inc()
            TOOL_DURATION.labels(tool=name).observe(time.perf_counter() - started_at)
            span.set_attribute("agent.tool.status", "ok")
            span.add_event(
                "tool.completed",
                {"tool.result": json.dumps(_mask(result), ensure_ascii=False)},
            )
            return result
        except Exception as error:
            TOOL_CALLS.labels(tool=name, status="error").inc()
            TOOL_DURATION.labels(tool=name).observe(time.perf_counter() - started_at)
            span.set_attribute("agent.tool.status", "error")
            safe_error = str(_mask(str(error)))
            span.record_exception(ValueError(safe_error))
            span.set_status(trace.Status(trace.StatusCode.ERROR, safe_error))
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
            raise PedidoNaoEncontrado(f"Pedido {codigo} não encontrado")
        return {"codigo": codigo, **ORDERS[codigo]}

    return _record_tool("consultar_pedido", {"codigo": codigo}, operation)


def abrir_chamado(assunto: str) -> dict:
    return _record_tool(
        "abrir_chamado",
        {"assunto": assunto},
        lambda: {"protocolo": "CH-3001", "status": "aberto"},
    )


def _buscar_artigo(termo: str) -> dict:
    """Procura uma orientação interna por assunto: senha, entrega ou pagamento."""
    return buscar_artigo(termo)


def _consultar_pedido(codigo: str) -> dict:
    """Consulta um pedido fictício pelo código, por exemplo PED-1042."""
    return consultar_pedido(codigo)


def _abrir_chamado(assunto: str) -> dict:
    """Abre um chamado de suporte para um assunto informado."""
    return abrir_chamado(assunto)


from langchain_core.tools import StructuredTool

langchain_tools = [
    StructuredTool.from_function(_buscar_artigo, name="buscar_artigo"),
    StructuredTool.from_function(_consultar_pedido, name="consultar_pedido"),
    StructuredTool.from_function(_abrir_chamado, name="abrir_chamado"),
]
