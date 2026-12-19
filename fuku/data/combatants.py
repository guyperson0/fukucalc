from dataclasses import dataclass
from fuku.data.affinity import Affinity, NONE
from fuku.data.element import Element

@dataclass(frozen=True)
class Combatant:
    id: str
    name: str
    stats: dict[str, float]
    affinities: dict[Element | str, Affinity]
    passives: tuple[str, ...]

    def getAffinity(self, element: Element | str) -> Affinity:
        return self.affinities.get(element, NONE)

@dataclass()
class Status:
    id: str
    effects: tuple = ()
    ailment: None = None # TODO: add