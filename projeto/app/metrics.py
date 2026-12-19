from prometheus_client import Counter, Histogram


REQUESTS = Counter(
    "agent_requests_total", "Requisições HTTP recebidas pelo agente", ["status_class"]
)
REQUEST_DURATION = Histogram(
    "agent_request_duration_seconds",
    "Duração total das requisições HTTP",
    buckets=(0.05, 0.1, 0.25, 0.5, 1, 2, 5, 10),
)
TASKS = Counter("agent_tasks_total", "Tarefas processadas pelo agente", ["completed"])
TOOL_CALLS = Counter(
    "agent_tool_calls_total", "Chamadas de ferramenta", ["tool", "status"]
)
TOOL_DURATION = Histogram(
    "agent_tool_duration_seconds",
    "Duração de chamadas de ferramenta",
    ["tool"],
)
ESTIMATED_TOKENS = Counter(
    "agent_estimated_tokens_total", "Tokens aproximados do cenário simulado", ["direction"]
)
ESTIMATED_COST = Histogram(
    "agent_estimated_cost_usd",
    "Custo didático aproximado por execução, não faturamento real",
    buckets=(0.00001, 0.00005, 0.0001, 0.0005, 0.001, 0.005),
)
