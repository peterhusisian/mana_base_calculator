from dataclasses import dataclass
from typing import Tuple

from mtg.board.diff.requirement.requirement import Requirement
from mtg.board.diff.requirement.requirement_type import RequirementType


@dataclass(frozen = True)
class NOrMoreLandsRequirement(Requirement):
    amount: int
    requirement_type: RequirementType = RequirementType.AT_MOST_N_LANDS
