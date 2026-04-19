from enum import Enum


class RequirementType(Enum):
    LIFE_LOSS = "LIFE_LOSS" # used for shock lands, and others
    AT_MOST_N_LANDS = "AT_MOST_N_LANDS" # used for fast lands
    N_OR_MORE_LANDS = "N_OR_MORE_LANDS" # used for slow lands
    VERGE_REQUIREMENT = "VERGE_REQUIREMENT" # used to specify that a basic land type may be needed to enable something, such as a verge's other color
    AT_MOST_N_TURNS = "AT_MOST_N_TURNS" # used for starting town
    ALWAYS_SATISFIED = "ALWAYS_SATISFIED" # could see a no-op being useful instead of returning None for requirements and type-checking it.
    FETCHABLE_EXISTS = "FETCHABLE_EXISTS" # used for fetchlands to specify that a fetchable must exist.
    ENTERS_TAPPED = "ENTERS_TAPPED"