from enum import StrEnum
from dataclasses import dataclass

from fuku.data.element import Element

class AttackTarget(StrEnum):
    SINGLE   = "Single"
    MULTIPLE = "Multiple"
    RANDOM   = "Random" # not planning on actually implementing this but just in case

class AttackType(StrEnum):
    PHYSICAL   = "Physical"
    MAGIC      = "Magic"
    SPECIAL    = "Special"
    DAMAGELESS = "Damageless" # for ailment and instakill attacks

@dataclass(frozen=True)
class AttackBase:
    name: str
    attacktype: AttackType
    element: Element
    power: float
    min_hits: int
    max_hits: int
    miss: float
    crit: float
    target: AttackTarget
    tags: frozenset[str] = frozenset()