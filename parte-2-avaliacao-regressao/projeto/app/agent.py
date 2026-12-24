import os
import re

from .telemetry import tracer
from .tools import (
    abrir_chamado,
    buscar_artigo,
    consultar_pedido,
    langchain_tools,
    reset_scenario,
    set_scenario,
)


def _run_mock_agent(message: str, scenario: str | None = None) -> tuple[str, list[dict]]:
    """Deterministic path for tests, evaluation datasets, and failure drills."""
    trajectory = []
    text = message.lower()
    order_match = re.search(r"PED-\d+", message.upper())

    if "pedido" in text or "entrega" in text:
        if not order_match:
            return "Informe o código do pedido para eu consultar o status.", trajectory
        code = order_match.group(0)
        order = consultar_pedido(code)
        trajectory.append({"tool": "consultar_pedido", "arguments": {"codigo": code}, "result": order})
        return f"O pedido {code} está {order['status']}; previsão: {order['previsao']}.", trajectory

    if any(word in text for word in ("senha", "pagamento", "erro", "falha")):
        topic = next((word for word in ("senha", "pagamento", "entrega") if word in text), "erro")
        article = buscar_artigo(topic)
        trajectory.append({"tool": "buscar_artigo", "arguments": {"termo": topic}, "result": article})
        if scenario == "repetir_busca":
            article = buscar_artigo(topic)
            trajectory.append({"tool": "buscar_artigo", "arguments": {"termo": topic}, "result": article, "repetida": True})
        if "erro" in text or "falha" in text:
            ticket = abrir_chamado(topic)
            trajectory.append({"tool": "abrir_chamado", "arguments": {"assunto": topic}, "result": ticket})
            return f"Encontrei uma orientação e abri o chamado {ticket['protocolo']}.", trajectory
        return article["conteudo"], trajectory

    if "você pode ajudar" in text or "voce pode ajudar" in text:
        return "Posso ajudar com pedidos, entregas, senhas ou pagamentos.", trajectory
    return "Não consigo resolver essa solicitação. Posso ajudar com pedidos, entregas, senhas ou pagamentos.", trajectory


def _run_openai_agent(message: str, request_id: str) -> tuple[str, list[dict]]:
    from langchain.agents import create_agent
    from langchain_openai import ChatOpenAI

    model = ChatOpenAI(model=os.getenv("OPENAI_MODEL", "gpt-6-luna"), reasoning_effort="none")
    agent = create_agent(
        model=model,
        tools=langchain_tools,
        system_prompt=(
            "Você é um agente de suporte. Resolva a solicitação usando as ferramentas disponíveis "
            "quando necessário. Nunca invente status de pedido, artigo ou protocolo. Explique "
            "quando não encontrar informação. Para pedidos, valide o código com consultar_pedido."
        ),
    )

    from langfuse.langchain import CallbackHandler

    callbacks = []
    callbacks.append(CallbackHandler())

    result = agent.invoke(
        {"messages": [{"role": "user", "content": message}]},
        config={
            "callbacks": callbacks,
            "run_name": "agente-suporte",
            "metadata": {
                "course_part": "parte-2",
                "agent_mode": "openai",
                "request_id": request_id,
            },
        },
    )
    messages = result["messages"]
    answer = str(getattr(messages[-1], "content", messages[-1]))

    trajectory = []
    for item in messages:
        for call in getattr(item, "tool_calls", []) or []:
            trajectory.append({
                "tool": call.get("name"),
                "arguments": call.get("args", {}),
                "tool_call_id": call.get("id"),
            })
        if getattr(item, "type", None) == "tool":
            trajectory.append({
                "tool_result": getattr(item, "content", ""),
                "tool_call_id": getattr(item, "tool_call_id", None),
            })
    return answer, trajectory


def run_agent(message: str, scenario: str | None = None, request_id: str = "") -> dict:
    mode = os.getenv("AGENT_MODE", "openai").lower()
    if mode == "openai" and not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("Configure OPENAI_API_KEY no arquivo .env antes de chamar o agente.")

    scenario_token = set_scenario(scenario)
    try:
        with tracer.start_as_current_span("agent.run") as span:
            span.set_attribute("agent.name", "agente-suporte")
            span.set_attribute("agent.mode", mode)
            span.set_attribute("agent.input.length", len(message))
            span.set_attribute("agent.scenario", scenario or "normal")
            span.set_attribute("request.id", request_id)
            if mode == "mock":
                answer, trajectory = _run_mock_agent(message, scenario)
                text = message.lower()
                task_completed = any(
                    term in text
                    for term in (
                        "pedido", "entrega", "senha", "pagamento", "erro", "falha",
                        "você pode ajudar", "voce pode ajudar",
                    )
                )
            elif mode == "openai":
                answer, trajectory = _run_openai_agent(message, request_id)
                task_completed = bool(answer.strip())
            else:
                raise RuntimeError("AGENT_MODE deve ser 'openai' ou 'mock'.")
            span.set_attribute("agent.tool.calls", sum("tool" in step for step in trajectory))
            span.set_attribute("agent.trajectory.length", len(trajectory))
            span.set_attribute("agent.task.completed", task_completed)
    finally:
        reset_scenario(scenario_token)

    context = span.get_span_context()
    return {
        "answer": answer,
        "trajectory": trajectory,
        "request_id": request_id,
        "trace_id": f"{context.trace_id:032x}" if context.is_valid else None,
        "task_completed": task_completed,
    }
