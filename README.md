# Simple Workflow Engine - Coding Assignment

## How to run
1. python -m venv venv
2. source venv/bin/activate   # Windows: venv\Scripts\activate
3. pip install -r requirements.txt
4. uvicorn app.main:app --reload --port 8000

## Endpoints
- POST /graph/create -> returns graph_id
- POST /graph/run -> body: {"graph_id": "...", "state": {...}} -> returns run_id
- GET /graph/state/{run_id} -> returns current state, log, status

## Implemented features
- Nodes as Python functions
- Shared state dictionary flowing through nodes
- Edges with simple branching and a loop example
- Tool registry for small helper functions
- Async execution using asyncio
