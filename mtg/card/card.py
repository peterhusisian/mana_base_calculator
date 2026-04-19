from abc import ABC, abstractmethod


class Card(ABC):

    @abstractmethod
    def is_land(self) -> bool:
        pass