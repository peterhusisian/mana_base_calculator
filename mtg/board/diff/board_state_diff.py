from typing import List, Union, Optional

from mtg.board.board_state import BoardState
from mtg.board.diff.resource_diff import ResourceDiff
from mtg.card.land import Land


class BoardStateDiff:


    def __init__(self,
                 life_diff: Optional[ResourceDiff[int]] = None,
                 land_diff: Optional[Union[ResourceDiff[Land], ResourceDiff[List[Land]]]] = None) -> None:
        '''
        :param life_diff: the difference in life incurred, if any (can be zero)
        :param land_diff:
        '''
        self.__life_diff: Union[ResourceDiff[int], None] = None

        if life_diff is not None and land_diff.resource_diff() != 0:
            self.__life_diff = life_diff

        self.__land_diff: Union[ResourceDiff[List[Land]], None] = None

        if land_diff is not None:
            if not isinstance(land_diff.resource_diff(), List):
                self.__land_diff = ResourceDiff(land_diff.diff_op(),
                                                                          [land_diff.resource_diff()])
            else:
                self.__land_diff = land_diff

    def life_diff(self) -> Union[ResourceDiff[int], None]:
        return self.__life_diff

    def land_diff(self) -> Union[ResourceDiff[List[Land]], None]:
        return self.__land_diff
