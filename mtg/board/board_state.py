from typing import List, Union

from mtg.board.diff.board_state_diff import BoardStateDiff
from mtg.board.diff.diff_operation import DiffOperation
from mtg.board.diff.resource_diff import ResourceDiff
from mtg.card.land import Land


class BoardState:

    def __init__(self, life: int = 20, lands: List[Land] = None) -> None:
        #TODO: this is going to need to include your library if fetchlands are going to eventually be implemented.
        #TODO: graveyard might matter for echoing deeps....
        
        self.__life: int = life
        self.__lands: List[Land] = []
        if lands is not None:
            self.__lands = [l for l in lands]


    def perform_diff(self, board_state_diff: BoardStateDiff) -> None:
        life_diff: Union[ResourceDiff[int], None] = board_state_diff.life_diff()
        land_diff: Union[ResourceDiff[List[Land]], None] = board_state_diff.land_diff()
        if life_diff is not None:
            if life_diff.diff_op() == DiffOperation.ADDITION:
                self.__life += life_diff.resource_diff()

            elif life_diff.diff_op() == DiffOperation.SUBTRACTION:
                # using elif just in case I add another diff op that wouldn't apply to this.
                self.__life -= life_diff.resource_diff()

        if land_diff is not None:
            if land_diff.diff_op() == DiffOperation.ADDITION:
                self.__lands.extend(land_diff.resource_diff())

            elif land_diff.diff_op() == DiffOperation.SUBTRACTION:
                # using elif just in case I add another diff op that wouldn't apply to this.
                for land_to_delete in land_diff.resource_diff():
                    self.__lands.remove(land_to_delete)

