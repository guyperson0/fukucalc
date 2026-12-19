from dataclasses import dataclass
from typing import overload

@dataclass(frozen=True)
class Affinity:
    name: str
    multiplier: float
    pierceable: bool
    negates: bool
    prefix: str = ""

    def __eq__(self, other: str) -> bool:
        return self.name.lower() == other.lower()

NONE         = Affinity("None", 1.0, False, False)
VULNERABLE   = Affinity("Vulnerable", 2.0, False, False, "FATAL!!!")
WEAK         = Affinity("Weak", 1.5, False, False, "Weak!")
DAMPEN       = Affinity("Dampen", 0.75, True, False, "Dampened!")
RESIST       = Affinity("Resist", 0.5, True, False, "Resist!")
NULL         = Affinity("Null", 0.0, True, True, "Blocked!")
DRAIN        = Affinity("Drain", 1.0, True, True, "Drained!")
REPEL        = Affinity("Repel", 1.0, False, True, "Repelled!")