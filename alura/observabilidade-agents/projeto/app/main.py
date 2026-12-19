from uuid import uuid4

from fastapi import FastAPI, HTTPException
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from pydantic import BaseModel, Field

from .agent import run_agent
from .telemetry import tracer


class ChatRequest(BaseModel):
    mensagem: str = Field(min_length=1, max_length=2000)
    cenario: str | None = None


app = FastAPI(title="Agente de suporte — laboratório de observabilidade")
FastAPIInstrumentor.instrument_app(app)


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
