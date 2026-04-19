from dataclasses import dataclass

from mtg.board.diff.requirement.diff_requirement import DiffRequirement
from mtg.board.diff.requirement.requirement_type import RequirementType


@dataclass(frozen = True)
class NOrMoreLandsRequirement(DiffRequirement):
    amount: int
    requirement_type: RequirementType = RequirementType.AT_MOST_N_LANDS
