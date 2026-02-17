from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from ascend_omega13.perception.structure_extractor import StructureExtractor
from ascend_omega13.utils.config import SystemConfig


@dataclass
class RepositoryScanner:
    config: SystemConfig

    def scan(self, root: str) -> dict:
        base = Path(root)
        extractor = StructureExtractor()
        summary = {
            "files": [],
            "entities": set(),
            "language_counts": {},
            "has_tests": False,
        }

        count = 0
        for path in base.rglob("*"):
            if not path.is_file() or path.name.startswith("."):
                continue
            if path.stat().st_size > self.config.max_file_bytes:
                continue
            if path.parts and any(p in {".git", "__pycache__"} for p in path.parts):
                continue
            count += 1
            if count > self.config.max_files_per_scan:
                break

            suffix = path.suffix.lower()
            rel = str(path.relative_to(base))
            summary["files"].append(rel)
            summary["language_counts"][suffix] = summary["language_counts"].get(suffix, 0) + 1
            if "test" in rel.lower():
                summary["has_tests"] = True
            if suffix in {".py", ".md", ".txt", ".log", ".yaml", ".yml", ".json"}:
                text = path.read_text(encoding="utf-8", errors="ignore")[:3000]
                summary["entities"].update(extractor.extract_entities(text))

        summary["entities"] = sorted(summary["entities"])
        summary["file_count"] = len(summary["files"])
        return summary
