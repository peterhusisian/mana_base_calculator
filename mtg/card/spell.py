from abc import ABC, abstractmethod

from mtg.card.card import Card
from mtg.card.mana_cost import ManaCost


class Spell(Card, ABC):

    @abstractmethod
    def casting_cost(self) -> ManaCost:
        pass

    def is_land(self) -> bool:
        return False