from __future__ import annotations

from dataclasses import dataclass


@dataclass
class CognitiveKernel:
    risk_threshold: int = 5

    def evaluate(self, action: dict) -> bool:
        if action.get("step") in {"network_attack", "exploit"}:
            return False
        return int(action.get("risk", 0)) <= self.risk_threshold

    def reason(self, context: dict) -> dict:
        confidence = 0.75 + min(0.2, len(context) * 0.02)
        return {
            "confidence": round(confidence, 2),
            "notes": "Constraint-aware deterministic reasoning",
        }
