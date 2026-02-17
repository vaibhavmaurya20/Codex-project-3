from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class Edge:
    source: str
    target: str
    relation: str


@dataclass
class WorldStateGraph:
    """Small in-memory graph built with stdlib data structures."""

    nodes: dict[str, dict[str, Any]] = field(default_factory=dict)
    edges: list[Edge] = field(default_factory=list)

    def add_entity(self, name: str, data: dict[str, Any] | None = None) -> None:
        self.nodes[name] = {**self.nodes.get(name, {}), **(data or {})}

    def relate(self, source: str, target: str, relation: str) -> None:
        self.edges.append(Edge(source=source, target=target, relation=relation))

    def get_entities(self, kind: str | None = None) -> list[str]:
        if kind is None:
            return sorted(self.nodes.keys())
        return sorted([name for name, data in self.nodes.items() if data.get("kind") == kind])

    def dependencies_of(self, entity: str) -> list[str]:
        return [edge.target for edge in self.edges if edge.source == entity and edge.relation == "depends_on"]

    def entities_by_priority(self) -> list[str]:
        return sorted(self.nodes.keys(), key=lambda n: self.nodes[n].get("priority", 99))
