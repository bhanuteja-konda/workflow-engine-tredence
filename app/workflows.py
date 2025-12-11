from typing import Dict, Any
from .models import NodeDef

def make_code_review_graph() -> Dict[str, Any]:
    nodes = {
        "extract": NodeDef(name="extract", func="node_extract", params={}).dict(),
        "complexity": NodeDef(name="complexity", func="check_complexity", params={"fn_code": ""}).dict(),
        "detect": NodeDef(name="detect", func="detect_smells", params={"code": ""}).dict(),
        "suggest": NodeDef(name="suggest", func="node_suggest", params={}).dict(),
        "score": NodeDef(name="score", func="node_score", params={}).dict()
    }
    edges = {
        "extract": "complexity",
        "complexity": "detect",
        "detect": "suggest",
        "suggest": {"loop": "detect", "ok": "score"},
        "score": None
    }
    return {"nodes": nodes, "edges": edges, "start": "extract"}
