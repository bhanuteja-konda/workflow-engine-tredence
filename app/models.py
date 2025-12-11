from pydantic import BaseModel
from typing import Dict, Any, Optional

class NodeDef(BaseModel):
    name: str
    func: str
    params: Optional[Dict[str, Any]] = {}

class GraphDef(BaseModel):
    nodes: Dict[str, NodeDef]
    edges: Dict[str, Any]
    start: str

class RunRequest(BaseModel):
    graph_id: str
    state: Dict[str, Any]
