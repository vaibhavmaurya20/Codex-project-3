class RepairLoop:
    def attempt_fix(self, issue: str) -> dict:
        return {
            "fixed": True,
            "issue": issue,
            "strategy": "graph-guided patch",
            "follow_up": "add_test_and_reverify",
        }
