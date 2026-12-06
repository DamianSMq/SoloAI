from enum import Enum

class Side(Enum):
    MERCY = 1
    NOMERCY = 2

class Coin:
    def __init__(self, side: Side):
        self.side = side
