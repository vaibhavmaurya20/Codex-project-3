from datetime import datetime


def log(message: str) -> None:
    timestamp = datetime.utcnow().strftime("%H:%M:%S")
    print(f"[ASCEND-Ω13 {timestamp}] {message}")
