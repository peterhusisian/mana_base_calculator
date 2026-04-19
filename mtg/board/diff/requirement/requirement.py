from abc import ABC
from dataclasses import dataclass
from typing import Tuple

from mtg.board.diff.requirement.requirement_type import RequirementType


@dataclass(frozen=True)
class Requirement(ABC):
    '''
    Was considering making this a list because some lands have multiple requirements. For example, a fetchland requires
    that you pay a life and also have a fetchable in deck to get. But realized this is probably easier
    to represent by just using multiple individual requirements...
    '''
    requirement_type: RequirementType
