class Verifier:
    def verify(self, goal: dict, spec: dict, analysis: dict | None = None) -> dict:
        issues: list[str] = []
        if not spec.get("requirements"):
            issues.append("missing requirements")

        if analysis and analysis.get("findings"):
            issues.append("security findings present")

        return {
            "status": "ok" if not issues else "needs_repair",
            "goal": goal["description"],
            "requirements_checked": len(spec.get("requirements", [])),
            "issues": issues,
        }
