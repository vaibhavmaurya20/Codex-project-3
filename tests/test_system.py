import tempfile
import unittest
from pathlib import Path

from ascend_omega13.core.orchestrator import Orchestrator
from ascend_omega13.core.world_state_graph import WorldStateGraph
from ascend_omega13.engineering.security_auditor import SecurityAuditor
from ascend_omega13.engineering.static_analyzer import StaticAnalyzer
from ascend_omega13.perception.repository_scanner import RepositoryScanner
from ascend_omega13.perception.structure_extractor import StructureExtractor
from ascend_omega13.utils.config import DEFAULT_CONFIG


class SystemTests(unittest.TestCase):
    def test_structure_extractor(self):
        extractor = StructureExtractor()
        entities = extractor.extract_entities("AlphaBeta gamma_delta z")
        self.assertIn("AlphaBeta", entities)

    def test_world_graph(self):
        graph = WorldStateGraph()
        graph.add_entity("api", {"kind": "service"})
        graph.add_entity("db", {"kind": "database"})
        graph.relate("api", "db", "depends_on")
        self.assertEqual(graph.dependencies_of("api"), ["db"])

    def test_static_analyzer_flags_pass(self):
        analyzer = StaticAnalyzer()
        report = analyzer.analyze("def stub():\n    pass\n")
        self.assertTrue(report["issues"])

    def test_security_auditor_detects_eval(self):
        auditor = SecurityAuditor()
        report = auditor.analyze("def run(x):\n    return eval(x)\n")
        self.assertGreaterEqual(len(report["findings"]), 1)

    def test_repository_scanner_and_bootstrap(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "app.py").write_text("def hello():\n    return 1\n", encoding="utf-8")
            scanner = RepositoryScanner(DEFAULT_CONFIG)
            scan = scanner.scan(str(root))
            self.assertEqual(scan["file_count"], 1)

            orchestrator = Orchestrator()
            orchestrator.bootstrap_from_repository(root)
            reports = orchestrator.run(cycles=1)
            self.assertEqual(len(reports), 1)


if __name__ == "__main__":
    unittest.main()
