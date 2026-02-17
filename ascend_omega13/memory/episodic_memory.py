from dataclasses import dataclass, field


@dataclass
class EpisodicMemory:
    events: list[dict] = field(default_factory=list)

    def record(self, event: dict) -> None:
        self.events.append(event)
