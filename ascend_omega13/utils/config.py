from dataclasses import dataclass


@dataclass(frozen=True)
class SystemConfig:
    max_goals_per_cycle: int = 3
    safe_mode: bool = True
    target_hardware: str = "i3/8GB/SSD"
    max_file_bytes: int = 120_000
    max_files_per_scan: int = 300


DEFAULT_CONFIG = SystemConfig()
