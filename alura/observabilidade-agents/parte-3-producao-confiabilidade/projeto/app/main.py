from uuid import uuid4
import time

from fastapi import FastAPI, HTTPException
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from pydantic import BaseModel, Field
from prometheus_client import make_asgi_app

from .agent import run_agent
from .metrics import REQUESTS, REQUEST_DURATION
from .telemetry import tracer


class ChatRequest(BaseModel):
    mensagem: str = Field(min_length=1, max_length=2000)
    cenario: str | None = None


app = FastAPI(title="Agente de suporte — laboratório de observabilidade")
FastAPIInstrumentor.instrument_app(app)
app.mount("/metrics", make_asgi_app())


@app.middleware("http")
async def record_request_metrics(request, call_next):
    if request.url.path in {"/health", "/metrics"}:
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


@app.post("/chat")
def chat(request: ChatRequest):
    request_id = str(uuid4())
    with tracer.start_as_current_span("agent.request"):
        from opentelemetry import trace

        trace.get_current_span().set_attribute("request.id", request_id)
        try:
            return run_agent(request.mensagem, request.cenario, request_id)
        except ValueError as error:
            raise HTTPException(status_code=404, detail=str(error)) from error
        except RuntimeError as error:
            raise HTTPException(status_code=503, detail=str(error)) from error
