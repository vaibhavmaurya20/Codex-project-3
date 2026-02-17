from __future__ import annotations


def score_action(action: dict) -> float:
    impact = float(action.get("impact", 1.0))
    risk = float(action.get("risk", 1.0))
    reversibility = float(action.get("reversibility", 1.0))
    return round((impact * reversibility) / max(risk, 0.1), 2)
