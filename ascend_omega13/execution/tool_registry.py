from dataclasses import dataclass, field
from typing import Callable


@dataclass
class ToolRegistry:
    tools: dict[str, Callable] = field(default_factory=dict)

    def register(self, name: str, fn: Callable) -> None:
        self.tools[name] = fn

    def get(self, name: str) -> Callable | None:
        return self.tools.get(name)
