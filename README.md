# ASCEND-Ω13 (Omega-13 Fusion Core)

ASCEND-Ω13 is a **lightweight, deterministic cognitive engineering framework** for autonomous software workflows on low-end hardware.

## What this project is
- A modular reference system for repository understanding, goal generation, execution planning, verification, repair loops, and memory.
- CPU-first design targeting constrained machines (e.g., i3 + 8 GB RAM + SSD).
- A practical architecture you can extend for coding automation, debugging workflows, and safe static analysis.

## What this project is not
- Not a trained frontier model replacement.
- Not a guarantee of outperforming proprietary large models across all reasoning tasks.
- Not an offensive exploitation framework.

## Current capabilities
- Repository scanning and single-pass structure ingestion.
- Graph-based world state and prioritized autonomous goals.
- Deterministic action scoring with constraint-aware execution.
- Lightweight static security checks and repair-loop hooks.
- Disk-backed long-term memory for continuous iterative improvement.

## Quick start
```bash
python -m ascend_omega13.main --cycles 1 --scan-root .
```

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Project layout
- `ascend_omega13/core`: orchestration, world-state graph, goals, reasoning.
- `ascend_omega13/perception`: repository scanner and text/code/log parsers.
- `ascend_omega13/engineering`: planning/spec/static-analysis/test/security modules.
- `ascend_omega13/execution`: execution fabric, sandbox and tool registry.
- `ascend_omega13/verification`: verification and repair loop.
- `ascend_omega13/memory`: persistent and episodic memory components.
- `tests`: baseline regression tests.
