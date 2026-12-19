import re

from opentelemetry import trace

from .telemetry import tracer
from .tools import abrir_chamado, buscar_artigo, consultar_pedido


def run_agent(message: str, scenario: str | None = None) -> dict:
    trajectory = []
    text = message.lower()

    with tracer.start_as_current_span("agent.run") as span:
        span.set_attribute("agent.name", "agente-suporte")
        span.set_attribute("agent.input.length", len(message))

        order_match = re.search(r"PED-\d+", message.upper())
        if "pedido" in text or "entrega" in text:
            if not order_match:
                answer = "Informe o código do pedido para eu consultar o status."
            else:
                code = order_match.group(0)
                trajectory.append({"tool": "consultar_pedido", "arguments": {"codigo": code}})
                order = consultar_pedido(code)
                trajectory[-1]["result"] = order
                answer = f"O pedido {code} está {order['status']}; previsão: {order['previsao']}."
        elif any(word in text for word in ("senha", "pagamento", "erro", "falha")):
            topic = next(
                (word for word in ("senha", "pagamento", "entrega") if word in text),
                "erro",
            )
            trajectory.append({"tool": "buscar_artigo", "arguments": {"termo": topic}})
            article = buscar_artigo(topic)
            trajectory[-1]["result"] = article

            if scenario == "repetir_busca":
                span.add_event("demo.injected_redundant_call")
                trajectory.append(
                    {"tool": "buscar_artigo", "arguments": {"termo": topic}, "repetida": True}
                )
                article = buscar_artigo(topic)
                trajectory[-1]["result"] = article

            if "erro" in text or "falha" in text:
                trajectory.append({"tool": "abrir_chamado", "arguments": {"assunto": topic}})
                ticket = abrir_chamado(topic)
                trajectory[-1]["result"] = ticket
                answer = f"Encontrei uma orientação e abri o chamado {ticket['protocolo']}."
            else:
                answer = article["conteudo"]
        else:
            answer = "Posso ajudar com pedidos, entregas, senhas ou pagamentos."

        span.set_attribute("agent.trajectory.length", len(trajectory))
        span.set_attribute("agent.task.completed", True)

    context = trace.get_current_span().get_span_context()
    return {
        "answer": answer,
        "trajectory": trajectory,
        "trace_id": f"{context.trace_id:032x}" if context.is_valid else None,
    }
