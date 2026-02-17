import ast


class ASTSynthesizer:
    def generate_function_stub(self, name: str) -> str:
        mod = ast.Module(
            body=[
                ast.FunctionDef(
                    name=name,
                    args=ast.arguments(posonlyargs=[], args=[], kwonlyargs=[], kw_defaults=[], defaults=[]),
                    body=[ast.Pass()],
                    decorator_list=[],
                )
            ],
            type_ignores=[],
        )
        return ast.unparse(mod) + "\n"
