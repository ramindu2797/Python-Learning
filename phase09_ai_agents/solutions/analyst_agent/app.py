"""HTTP API. Run from the folder that contains analyst_agent/:  uvicorn analyst_agent.app:app --reload"""
import uuid

from fastapi import Depends, FastAPI, HTTPException, Request
from pydantic import BaseModel, Field

from .agent import run_agent
from .config import get_client

app = FastAPI(title="Kelani Credit analyst agent")


def get_llm_client():
    return get_client()


class AnalyseRequest(BaseModel):
    question: str = Field(min_length=5, max_length=2000)


class AnalyseResponse(BaseModel):
    answer: str
    sources: list[str]
    tool_calls: int
    request_id: str


@app.middleware("http")
async def add_request_id(request: Request, call_next):
    request.state.request_id = uuid.uuid4().hex[:12]
    response = await call_next(request)
    response.headers["X-Request-ID"] = request.state.request_id
    return response


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/analyse", response_model=AnalyseResponse)
def analyse(req: AnalyseRequest, request: Request, client=Depends(get_llm_client)):
    rid = request.state.request_id
    try:
        result = run_agent(client, req.question)
    except Exception as e:
        print(f"[{rid}] agent error: {e!r}")
        raise HTTPException(status_code=503, detail=f"analyst unavailable (request {rid})")
    return AnalyseResponse(answer=result["answer"], sources=result["sources"],
                           tool_calls=len(result["tool_calls"]), request_id=rid)
