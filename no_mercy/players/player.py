from abc import ABC, abstractmethod

class Player(ABC):
    def __init__(self, name: str):
        self.name = name