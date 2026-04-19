from abc import ABC, abstractmethod
from typing import List, Tuple

from mtg.card.card import Card
from mtg.card.mana_pip import ManaPip


class Land(ABC, Card):

    def __init__(self, is_untapped:bool = True) -> None:

        self.__untapped: bool = is_untapped

    @abstractmethod
    def taps_for(self) -> Tuple[Tuple[ManaPip]]:
        '''
        Some lands, like hallowed fountain, tap for two colors (blue or white).

        Some lands, like ancient tomb, tap for more than one mana (CC)

        Some lands, like starting town, can tap for all 6 colors (WUBRG + C)

        Some lands, like castle garenbrig (which I don't know if I'll bother implementing but just for sake of
        example), can tap for a G or more than a G. Basic jist is, each land has a number of possible colors it
        can produce, and a land may even be able to produce more than one mana on a certain number of these modalities.

        We represent the output as a Tuple[Tuple[ManaPip]] so that we can list all possible colors that could be
        produced by tapping this land. It's important to keep them separate like this, too, because tapping
        certain lands for certain types of its output may incur a different cost (for example, starting town
        is painless to tap for C but takes a life to tap for any other color).


        Honestly this gets weird even just with fetchlands....
        :return:
        '''
        pass


    @abstractmethod
    def enter_conditions(self):

    @abstractmethod
    def enter_untapped_conditions(self):
        # TODO
        pass

    @abstractmethod
    def __eq__(self, other: object) -> bool:
        pass


    def untap(self) -> None:
        self.__untapped = True

    def tap(self) -> None:
        self.__untapped = False

    def is_untapped(self) -> bool:
            return self.__untapped

    def is_land(self) -> bool:
        return True