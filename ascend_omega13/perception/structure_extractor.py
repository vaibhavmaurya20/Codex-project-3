import re


class StructureExtractor:
    token_re = re.compile(r"\b[A-Za-z_][A-Za-z0-9_]{3,}\b")

    def extract_entities(self, text: str) -> list[str]:
        return sorted(set(self.token_re.findall(text)))
