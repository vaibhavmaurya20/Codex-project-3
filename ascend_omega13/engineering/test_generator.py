class TestGenerator:
    def create_smoke_test(self, target: str) -> str:
        return f"def test_{target}_smoke():\n    assert True\n"
