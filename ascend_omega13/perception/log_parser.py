class LogParser:
    def parse(self, logs: str) -> dict:
        lines = logs.splitlines()
        return {
            "errors": [l for l in lines if "ERROR" in l],
            "warnings": [l for l in lines if "WARN" in l],
        }
