from abc import ABC, abstractmethod

class Effect(ABC):
    @abstractmethod
    def __call__(self, game, player):
        pass
