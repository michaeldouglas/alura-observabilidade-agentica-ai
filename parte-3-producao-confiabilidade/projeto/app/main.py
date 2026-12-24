from uuid import uuid4
import time

from fastapi import Body, FastAPI, HTTPException, Response
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from pydantic import BaseModel, Field
from prometheus_client import make_asgi_app

from .agent import run_agent
from .metrics import REQUESTS, REQUEST_DURATION
from .telemetry import tracer
from .tools import PedidoNaoEncontrado


class ChatRequest(BaseModel):
    mensagem: str = Field(min_length=1, max_length=2000)
    cenario: str | None = None


app = FastAPI(title="Agente de suporte — laboratório de observabilidade")
FastAPIInstrumentor.instrument_app(app)
app.mount("/metrics", make_asgi_app())


@app.middleware("http")
async def record_request_metrics(request, call_next):
    if request.method != "POST" or request.url.path != "/chat":
        return await call_next(request)
    started_at = time.perf_counter()
    try:
        response = await call_next(request)
    except Exception:
        REQUESTS.labels(status_class="5xx").inc()
        REQUEST_DURATION.observe(time.perf_counter() - started_at)
        raise
    status_class = f"{response.status_code // 100}xx"
    REQUESTS.labels(status_class=status_class).inc()
    REQUEST_DURATION.observe(time.perf_counter() - started_at)
    return response


@app.get("/health")
def health():
    return {"status": "ok"}


CHAT_EXAMPLES = {
    "pedido": {
        "summary": "Consultar um pedido",
        "value": {"mensagem": "Onde está o pedido PED-1042?"},
    },
    "inexistente": {
        "summary": "Investigar um pedido inexistente",
        "value": {"mensagem": "Consulte o pedido PED-0000."},
    },
    "senha": {
        "summary": "Buscar o artigo de senha",
        "value": {"mensagem": "Use buscar_artigo com o termo senha e explique como redefinir minha senha."},
    },
    "lentidao": {
        "summary": "Comparar a busca com atraso de 2,5 s",
        "value": {
            "mensagem": "Use buscar_artigo com o termo senha e explique como redefinir minha senha.",
            "cenario": "lentidao_ferramenta",
        },
    },
}


@app.post("/chat")
def chat(response: Response, request: ChatRequest = Body(openapi_examples=CHAT_EXAMPLES)):
    request_id = str(uuid4())
    with tracer.start_as_current_span("agent.request") as span:
        span.set_attribute("request.id", request_id)
        headers = {"X-Request-ID": request_id}
        context = span.get_span_context()
        if context.is_valid:
            headers["X-Trace-ID"] = f"{context.trace_id:032x}"
        response.headers.update(headers)
        try:
            return run_agent(request.mensagem, request.cenario, request_id)
        except PedidoNaoEncontrado as error:
            raise HTTPException(status_code=404, detail=str(error), headers=headers) from error
        except RuntimeError as error:
            raise HTTPException(status_code=503, detail=str(error), headers=headers) from error
