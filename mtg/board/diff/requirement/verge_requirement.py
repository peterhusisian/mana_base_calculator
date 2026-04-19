from dataclasses import dataclass
from typing import Set

from mtg.board.diff.requirement.diff_requirement import DiffRequirement
from mtg.board.diff.requirement.requirement_type import RequirementType
from mtg.card.mana_pip import ManaPip


@dataclass(frozen=True)
class VergeRequirement(DiffRequirement):
    basic_pips: Set[ManaPip]
    requirement_type: RequirementType = RequirementType.VERGE_REQUIREMENT