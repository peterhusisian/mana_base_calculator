from dataclasses import dataclass
from typing import Set, Tuple

from mtg.board.diff.requirement.requirement import Requirement
from mtg.board.diff.requirement.requirement_type import RequirementType
from mtg.card.mana_pip import ManaPip


@dataclass(frozen=True)
class VergeRequirement(Requirement):
    basic_pips: Set[ManaPip]
    requirement_type: RequirementType = RequirementType.VERGE_REQUIREMENT