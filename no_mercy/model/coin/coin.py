from enum import Enum

from no_mercy.model.effects import Effect


class Side(Enum):
    MERCY = 1
    NOMERCY = 2

class Coin:
    def __init__(self, side: Side):
        self.side = side
        self.effect: Effect = None
