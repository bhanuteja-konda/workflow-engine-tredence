from fastapi import FastAPI, HTTPException, BackgroundTasks
from uuid import uuid4
from .models import RunRequest
from .storage import graphs, runs
from .workflows import make_code_review_graph
from .engine import WorkflowEngine
import asyncio

app = FastAPI()
engine = WorkflowEngine()

@app.post("/graph/create")
def create_graph():
    graph_id = str(uuid4())
    graph = make_code_review_graph()
    graphs[graph_id] = graph
    return {"graph_id": graph_id}

@app.post("/graph/run")
def run_graph(payload: RunRequest, background_tasks: BackgroundTasks):
    graph_id = payload.graph_id
    if graph_id not in graphs:
        raise HTTPException(status_code=404, detail="graph not found")
    run_id = str(uuid4())
    runs[run_id] = {"state": payload.state, "log": [], "status": "running"}
    loop = asyncio.get_event_loop()
    loop.create_task(engine.execute(graph_id, run_id))
    return {"run_id": run_id}

@app.get("/graph/state/{run_id}")
def get_state(run_id: str):
    run = runs.get(run_id)
    if not run:
        raise HTTPException(status_code=404, detail="run not found")
    return {"state": run["state"], "log": run["log"], "status": run["status"]}
