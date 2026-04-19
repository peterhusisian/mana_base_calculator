from abc import ABC, abstractmethod
from typing import List, Tuple, Set

from mtg.card.card import Card
from mtg.card.mana_pip import ManaPip


class Land(ABC, Card):

    def __init__(self, is_untapped:bool = True) -> None:

        self.__untapped: bool = is_untapped

    @abstractmethod
    def is_basic(self) -> bool:
        '''
        :return: returns whether this land is a literal basic land.
        '''
        pass

    @abstractmethod
    def basic_land_types(self) -> Set[ManaPip]:
        '''
        :return: if this land has a basic land type (e.g. plains or sacred foundry), output the pips
        # of the basic land types the land has. This is basically used to specify whether a land is fetchable.
        '''
        pass

    @abstractmethod
    def tap_actions(self) -> Tuple[]:
        '''
        Specify "what are the possible things that can happen when I tap this?"

        For example: starting town could produce C for free, or a mana of any color for a life.

        Fetchlands could grab a land out of your deck. I suppose this will be incumbent upon what's actually in the
        deck... so this method would have to somehow have access to the contents of your library.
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