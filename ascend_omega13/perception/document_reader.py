from pathlib import Path


class DocumentReader:
    def read_text(self, path: str) -> dict:
        p = Path(path)
        return {
            "content": p.read_text(encoding="utf-8")[:5000],
            "type": p.suffix.lower().lstrip("."),
            "path": str(p),
        }
