class SpecBuilder:
    def build(self, goal: dict) -> dict:
        return {
            "requirements": [
                f"Improve reliability of {goal['target']}",
                "Add or update tests",
                "Preserve deterministic execution",
            ]
        }
