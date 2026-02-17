import ast


class CodeParser:
    def parse(self, code: str) -> dict:
        tree = ast.parse(code)
        return {
            "functions": [n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)],
            "classes": [n.name for n in ast.walk(tree) if isinstance(n, ast.ClassDef)],
        }
