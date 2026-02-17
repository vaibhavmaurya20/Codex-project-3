import argparse

from ascend_omega13.core.orchestrator import Orchestrator
from ascend_omega13.utils.logger import log


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="ASCEND-Ω13 deterministic engineering runtime")
    parser.add_argument("--cycles", type=int, default=1, help="Number of orchestration cycles")
    parser.add_argument("--scan-root", default=".", help="Repository root to scan")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    log("Starting ASCEND-Ω13 Fusion Core")
    orchestrator = Orchestrator()
    scan = orchestrator.bootstrap_from_repository(args.scan_root)
    log(f"scanned_files={scan['file_count']} entities={len(scan['entities'])}")
    orchestrator.run(cycles=args.cycles)


if __name__ == "__main__":
    main()
