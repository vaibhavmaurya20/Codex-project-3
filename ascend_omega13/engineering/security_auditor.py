from __future__ import annotations


class SecurityAuditor:
    """Pattern-based static security checks for low-resource systems."""

    RISK_PATTERNS = {
        "hardcoded_secret": ("api_key", "password=", "secret="),
        "command_injection": ("os.system(", "subprocess.Popen(", "shell=True"),
        "unsafe_eval": ("eval(", "exec("),
    }

    def analyze(self, code: str) -> dict:
        findings: list[dict] = []
        lowered = code.lower()
        for risk_id, patterns in self.RISK_PATTERNS.items():
            hits = [p for p in patterns if p.lower() in lowered]
            if hits:
                findings.append({"risk": risk_id, "patterns": hits, "severity": "high"})
        return {"findings": findings, "score": max(0, 100 - len(findings) * 25)}
