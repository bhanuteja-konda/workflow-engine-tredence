from typing import Dict, Any

def detect_smells(code: str) -> Dict[str, Any]:
    issues = 0
    if "TODO" in code:
        issues += 1
    if "print(" in code:
        issues += 1
    return {"issues": issues}

def check_complexity(fn_code: str) -> Dict[str, Any]:
    score = 1
    if "for " in fn_code or "while " in fn_code:
        score += 1
    if "if " in fn_code:
        score += 1
    return {"complexity": score}

TOOLS = {
    "detect_smells": detect_smells,
    "check_complexity": check_complexity
}
