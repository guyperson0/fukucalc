from fuku.data.affinity import *
from fuku.data.attack import *
from fuku.data.combatants import *
from fuku.data.element import *
import numpy as np

from util.roller import roll_range

EVOLI = Combatant(
        "EVOLI", "Evoli",
        {
            "Strength": 91,
            "Magic": 1,
            "Agility": 66,
            "Endurance": 55,
            "Luck": 80
        },
        {
            SHOT: DAMPEN,
            FIRE: VULNERABLE,
            ICE: VULNERABLE,
            ELECTRIC: DRAIN,
            PSY: RESIST,
            NUCLEAR: REPEL,
            BLESS: NULL,
            CURSE: REPEL
        },
        (
            "Apt Pupil",
            "Weapons Master",
            "Snake Eyes",
            "War Wrappings"
        ))

AYM = Combatant(
        "AYM", "Aym",
        {
            "Strength": 1,
            "Magic": 99,
            "Agility": 60,
            "Endurance": 99,
            "Luck": 25
        },
        {
            FIRE: WEAK,
            ICE: RESIST,
            ELECTRIC: RESIST,
            BLESS: RESIST,
            CURSE: NULL
        },
        ())

SKILL = AttackBase(
    "Vicious Strike",
    AttackType.PHYSICAL,
    STRIKE,
    100,
    1,
    1,
    0.08,
    0.07,
    AttackTarget.SINGLE
)

OFFENSE_FACTOR    =  1.0
DEFENSE_FACTOR    =  1.1
DAMAGE_EXP        =  0.7
MIN_DAMAGE_FACTOR =  1/6

DAMAGE_RNG_MIN    =  0.95
DAMAGE_RNG_MAX    =  1.05

AGILITY_FACTOR    =  1.0
MIN_HIT_RATE      =  0.3

CRITICAL_FACTOR   =  1.0
MIN_CRIT_FACTOR   =  0.2
MIN_CRIT_INFL     = -0.2
MAX_CRIT_INFL     =  0.2

IK_FACTOR         =  1.0
MIN_IK_FACTOR     =  0.2
MIN_IK_INFL       = -0.2
MAX_IK_INFL       =  0.2

AIL_FACTOR        =  1
MIN_AIL_FACTOR    =  0.2
MIN_AIL_INFL      = -0.2
MAX_AIL_INFL      = -0.2

@dataclass(frozen=True)
class Result:
    dmgtotal: int
    miss: bool
    crit: bool
    instakill: bool

def base_dmg(skill: AttackBase, of: Combatant, df: Combatant) -> int:
    # TODO: add special functionality
    atk = of.stats["Strength"] if skill.attacktype is AttackType.PHYSICAL else of.stats["Magic"]
    dmg = (((atk * OFFENSE_FACTOR) / (df.stats["Endurance"] * DEFENSE_FACTOR)) ** DAMAGE_EXP) * skill.power
    return round(max(dmg, skill.power * MIN_DAMAGE_FACTOR))

def hit_rate(skill: AttackBase, of: Combatant, df: Combatant) -> float:
    if (of.affinities[skill.element].negates):
        return 1.0

    stat_influence = (of.stats["Agility"] - df.stats["Agility"]) / (100.0 * AGILITY_FACTOR)
    return max(1.0 + stat_influence - skill.miss, MIN_HIT_RATE)

def crit_rate(skill: AttackBase, of: Combatant, df: Combatant) -> float:
    # TODO: rebellion and like everything else
    stat_influence = (of.stats["Luck"] - df.stats["Luck"]) / (100.0 * CRITICAL_FACTOR)
    return max(skill.crit + np.clip(MIN_CRIT_INFL, MAX_CRIT_INFL, stat_influence), skill.crit * MIN_CRIT_FACTOR)

def calculate(skill: AttackBase, of: Combatant, df: Combatant):
    return max(round(base_dmg(skill, of, df) * roll_range(DAMAGE_RNG_MIN, DAMAGE_RNG_MAX)), 0)

print(calculate(SKILL, EVOLI, AYM))