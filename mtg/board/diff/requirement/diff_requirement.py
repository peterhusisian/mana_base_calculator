from abc import ABC
from dataclasses import dataclass

from mtg.board.diff.requirement.requirement_type import RequirementType


@dataclass(frozen=True)
class DiffRequirement(ABC):
    requirement_type: RequirementType
