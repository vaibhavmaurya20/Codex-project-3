import ast


class StaticAnalyzer:
    def analyze(self, code: str) -> dict:
        tree = ast.parse(code)
        has_pass = any(isinstance(node, ast.Pass) for node in ast.walk(tree))
        issues = ["contains placeholder pass statements"] if has_pass else []
        return {"issues": issues}
