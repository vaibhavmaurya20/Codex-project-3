from dataclasses import dataclass, field


@dataclass
class ConceptGraph:
    links: dict[str, list[str]] = field(default_factory=dict)

    def connect(self, source: str, target: str) -> None:
        self.links.setdefault(source, []).append(target)
