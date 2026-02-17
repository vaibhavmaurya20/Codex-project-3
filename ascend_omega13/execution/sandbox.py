from dataclasses import dataclass


@dataclass
class SandboxPolicy:
    allow_shell: bool = True
    allow_network: bool = False

    def is_action_allowed(self, action: str) -> bool:
        if action == "network" and not self.allow_network:
            return False
        return True
