import asyncio
from typing import Dict, Any
from .storage import graphs, runs
from .tools import TOOLS

class WorkflowEngine:
    def __init__(self):
        pass

    async def run_node(self, node_def, state):
        func_name = node_def.func
        fn = getattr(self, f"{func_name}", None)
        if fn:
            return await fn(node_def, state)
        tool = TOOLS.get(func_name)
        if tool:
            return tool(**(node_def.params or {}), **state)
        return state

    async def execute(self, graph_id: str, run_id: str):
        graph = graphs[graph_id]
        state = runs[run_id]["state"]
        log = runs[run_id]["log"]
        current = graph["start"]
        visited = 0
        while current:
            node_def = graph["nodes"][current]
            log.append(f"start:{current}")
            res = await self.run_node(node_def, state)
            if isinstance(res, dict):
                state.update(res)
            log.append(f"end:{current} state_snapshot:{dict(state)}")
            next_node = graph["edges"].get(current)
            if isinstance(next_node, dict):
                if state.get("quality_score", 0) < state.get("threshold", 100):
                    current = next_node.get("loop")
                else:
                    current = next_node.get("ok")
            else:
                current = next_node
            visited += 1
            if visited > 200:
                log.append("stopped:too_many_iterations")
                break
            await asyncio.sleep(0)
        runs[run_id]["state"] = state
        runs[run_id]["status"] = "finished"
        return runs[run_id]

    async def node_extract(self, node_def, state):
        code = state.get("code", "")
        funcs = []
        for line in code.splitlines():
            if line.strip().startswith("def "):
                funcs.append(line.strip())
        return {"functions": funcs}

    async def node_suggest(self, node_def, state):
        issues = state.get("issues", 0)
        complexity = state.get("complexity", 0)
        suggestions = []
        if issues > 0:
            suggestions.append("Remove debug prints")
        if complexity > 2:
            suggestions.append("Refactor complex function")
        return {"suggestions": suggestions}

    async def node_score(self, node_def, state):
        issues = state.get("issues", 0)
        complexity = state.get("complexity", 0)
        score = max(0, 100 - (issues * 10 + complexity * 5))
        return {"quality_score": score}
