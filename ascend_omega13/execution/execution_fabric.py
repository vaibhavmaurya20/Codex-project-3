from __future__ import annotations

from dataclasses import dataclass

from ascend_omega13.core.cognitive_kernel import CognitiveKernel
from ascend_omega13.core.decision_engine import score_action
from ascend_omega13.core.world_state_graph import WorldStateGraph
from ascend_omega13.engineering.planner import Planner
from ascend_omega13.engineering.security_auditor import SecurityAuditor
from ascend_omega13.engineering.spec_builder import SpecBuilder
from ascend_omega13.engineering.test_generator import TestGenerator
from ascend_omega13.memory.long_term_memory import LongTermMemory
from ascend_omega13.verification.repair_loop import RepairLoop
from ascend_omega13.verification.verifier import Verifier
from ascend_omega13.utils.logger import log


@dataclass
class ExecutionFabric:
    kernel: CognitiveKernel
    graph: WorldStateGraph
    memory: LongTermMemory

    def __post_init__(self) -> None:
        self.planner = Planner()
        self.spec_builder = SpecBuilder()
        self.test_generator = TestGenerator()
        self.security_auditor = SecurityAuditor()
        self.verifier = Verifier()
        self.repair_loop = RepairLoop()

    def execute_goal(self, goal: dict) -> dict:
        plan = self.planner.break_down(goal)
        spec = self.spec_builder.build(goal)
        simulated_code = self._simulate_artifact(goal)
        analysis = self.security_auditor.analyze(simulated_code)

        for step in plan:
            base_risk = 2 if goal.get("goal_type") == "security" else 1
            action = {"step": step, "risk": base_risk, "impact": 1.3, "reversibility": 1.0}
            if self.kernel.evaluate(action):
                score = score_action(action)
                log(f"goal={goal['target']} step={step} score={score}")
            else:
                log(f"goal={goal['target']} step={step} blocked_by_constraints")

        result = self.verifier.verify(goal, spec, analysis=analysis)
        if result["status"] != "ok":
            repairs = [self.repair_loop.attempt_fix(issue) for issue in result["issues"]]
            result["repairs"] = repairs

        if goal.get("goal_type") == "testing":
            result["generated_test"] = self.test_generator.create_smoke_test(goal["target"])

        self.memory.store(f"goal:{goal['target']}", result)
        return result

    def _simulate_artifact(self, goal: dict) -> str:
        if goal.get("goal_type") == "security":
            return "def hardened():\n    return 'safe'\n"
        return "def module_logic(x):\n    return x\n"
