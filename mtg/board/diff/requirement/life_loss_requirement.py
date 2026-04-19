from dataclasses import dataclass

from mtg.board.diff.requirement.diff_requirement import DiffRequirement
from mtg.board.diff.requirement.requirement_type import RequirementType


@dataclass(frozen=True)
class LifeLossRequirement(DiffRequirement):
    amount: int
    requirement_type: RequirementType = RequirementType.LIFE_LOSS
