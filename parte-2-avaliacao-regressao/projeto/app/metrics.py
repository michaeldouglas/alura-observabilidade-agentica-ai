"""Low-cardinality operational metrics for the course agent."""

from prometheus_client import Counter, Histogram


REQUESTS = Counter(
    "agent_requests_total",
    "Requisições HTTP recebidas pelo agente",
    ["status_class"],
)
REQUEST_DURATION = Histogram(
    "agent_request_duration_seconds",
    "Duração total das requisições HTTP",
    buckets=(0.05, 0.1, 0.25, 0.5, 1, 2, 5, 10),
)
TOOL_CALLS = Counter(
    "agent_tool_calls_total",
    "Chamadas de ferramentas do agente",
    ["tool", "status"],
)
TOOL_DURATION = Histogram(
    "agent_tool_duration_seconds",
    "Duração das chamadas de ferramentas",
    ["tool"],
    buckets=(0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1, 2, 5),
)
