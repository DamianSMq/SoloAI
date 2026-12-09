from abc import ABC, abstractmethod

class Player(ABC):
    def __init__(self, name: str):
        self.name = name
        self.hand = []
    
    @property
    def n_cards(self) -> int:
        return len(self.hand)
    
    @abstractmethod
    def strategy(self, game) -> int:
        pass
        
    