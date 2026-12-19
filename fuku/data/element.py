from dataclasses import dataclass

BOOST_STEP = 0.15
SUPERBOOST_STEP = 0.25

@dataclass(frozen=True)
class Element():
    name: str
    counterable: bool = True  # mainly for almighty
    boost_step: float = BOOST_STEP # also almighty
    techs_on: tuple[str, ...] = () # TODO: when ailments are implemented

    def __eq__(self, other: str) -> bool:
        return self.name.lower() == other.lower()

STRIKE   = Element("Strike")
SHOT     = Element("Shot")
FIRE     = Element("Fire")
ICE      = Element("Ice")
ELECTRIC = Element("Electric")
WIND     = Element("Wind")
PSY      = Element("Psy")
NUCLEAR  = Element("Nuclear")
BLESS    = Element("Bless")
CURSE    = Element("Curse")
ALMIGHTY = Element("Almighty", False, SUPERBOOST_STEP)
MYSTIC   = Element("Mystic", True, SUPERBOOST_STEP)
FORCE    = Element("Force", False)