from dataclasses import dataclass
from typing import Tuple

from mtg.board.diff.requirement.requirement import Requirement
from mtg.board.diff.requirement.requirement_type import RequirementType


@dataclass(frozen=True)
class LifeLossRequirement(Requirement):
    amount: int
    requirement_type: RequirementType = RequirementType.LIFE_LOSS
