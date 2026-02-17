from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class LongTermMemory:
    def __init__(self, path: str = "ascend_omega13_ltm.json") -> None:
        self.path = Path(path)
        if not self.path.exists():
            self.path.write_text("{}", encoding="utf-8")

    def _load(self) -> dict[str, Any]:
        return json.loads(self.path.read_text(encoding="utf-8"))

    def store(self, key: str, value: Any) -> None:
        data = self._load()
        data[key] = value
        self.path.write_text(json.dumps(data, indent=2), encoding="utf-8")

    def get(self, key: str, default: Any = None) -> Any:
        return self._load().get(key, default)
