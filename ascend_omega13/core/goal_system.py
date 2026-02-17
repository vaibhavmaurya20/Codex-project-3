from __future__ import annotations

from dataclasses import dataclass

from ascend_omega13.core.world_state_graph import WorldStateGraph


@dataclass
class GoalSystem:
    graph: WorldStateGraph
    max_goals_per_cycle: int = 3

    def generate_goals(self) -> list[dict]:
        goals: list[dict] = []
        for entity in self.graph.entities_by_priority():
            meta = self.graph.nodes.get(entity, {})
            if meta.get("kind") == "risk":
                goals.append(
                    {
                        "description": f"Mitigate risk in {entity}",
                        "target": entity,
                        "priority": 0,
                        "goal_type": "security",
                    }
                )
                continue

            goals.append(
                {
                    "description": f"Analyze and improve {entity}",
                    "target": entity,
                    "priority": meta.get("priority", 1),
                    "goal_type": "improvement",
                }
            )

            if meta.get("kind") == "module" and not meta.get("has_tests", False):
                goals.append(
                    {
                        "description": f"Add regression tests for {entity}",
                        "target": entity,
                        "priority": 0,
                        "goal_type": "testing",
                    }
                )

        if not goals:
            goals.append(
                {
                    "description": "Bootstrap repository understanding",
                    "target": "repository",
                    "priority": 1,
                    "goal_type": "bootstrap",
                }
            )

        goals.sort(key=lambda g: (g["priority"], g["description"]))
        return goals[: self.max_goals_per_cycle]
