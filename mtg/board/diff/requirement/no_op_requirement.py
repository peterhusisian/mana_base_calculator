from dataclasses import dataclass

from mtg.board.diff.requirement.diff_requirement import DiffRequirement
from mtg.board.diff.requirement.requirement_type import RequirementType


@dataclass(frozen=True)
class NoOpRequirement(DiffRequirement):
    requirement_type: RequirementType = RequirementType.ALWAYS_SATISFIED