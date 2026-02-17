from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from ascend_omega13.core.cognitive_kernel import CognitiveKernel
from ascend_omega13.core.goal_system import GoalSystem
from ascend_omega13.core.world_state_graph import WorldStateGraph
from ascend_omega13.execution.execution_fabric import ExecutionFabric
from ascend_omega13.memory.long_term_memory import LongTermMemory
from ascend_omega13.perception.repository_scanner import RepositoryScanner
from ascend_omega13.utils.config import DEFAULT_CONFIG, SystemConfig
from ascend_omega13.utils.logger import log


@dataclass
class Orchestrator:
    graph: WorldStateGraph = field(default_factory=WorldStateGraph)
    memory: LongTermMemory = field(default_factory=LongTermMemory)
    kernel: CognitiveKernel = field(default_factory=CognitiveKernel)
    config: SystemConfig = DEFAULT_CONFIG

    def __post_init__(self) -> None:
        self.scanner = RepositoryScanner(self.config)
        self.goals = GoalSystem(self.graph, max_goals_per_cycle=self.config.max_goals_per_cycle)
        self.executor = ExecutionFabric(self.kernel, self.graph, self.memory)

    def bootstrap_from_repository(self, root: str | Path = ".") -> dict:
        scan = self.scanner.scan(str(root))
        self.graph.add_entity("repository", {"kind": "system", "priority": 1, "files": scan["file_count"]})
        self.graph.add_entity(
            "core_module",
            {"kind": "module", "priority": 1, "has_tests": scan["has_tests"]},
        )
        if not scan["has_tests"]:
            self.graph.add_entity("missing_tests", {"kind": "risk", "priority": 0})
            self.graph.relate("core_module", "missing_tests", "depends_on")
        self.memory.store("repository_scan", scan)
        return scan

    def run(self, cycles: int = 1) -> list[dict]:
        reports: list[dict] = []
        for cycle in range(cycles):
            log(f"cycle={cycle + 1} start")
            cycle_report = {"cycle": cycle + 1, "results": []}
            for goal in self.goals.generate_goals():
                cycle_report["results"].append(self.executor.execute_goal(goal))
            reports.append(cycle_report)
            log(f"cycle={cycle + 1} done")
        self.memory.store("last_run", reports)
        return reports
