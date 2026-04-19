from typing import Set

from mtg.card.mana_pip import ManaPip


class ManaCost:

    def __init__(self, pips: Set[ManaPip], generic_cost: int) -> None:
        self.__pips: Set[ManaPip] = pips
        self.__generic_cost: int = generic_cost


    