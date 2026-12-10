from abc import ABC
from enum import Enum, auto

from no_mercy.cards.effects.effect import Effect


class Color(Enum):
    RED = auto()
    YELLOW = auto()
    GREEN = auto()
    BLUE = auto()

class Rank(Enum):
    # Numbers
    N0PASS = 0
    N1 = 1
    N2 = 2
    N3 = 3
    N4 = 4
    N5 = 5
    N6 = 6
    N7SWAP = 7
    N8 = 8
    N9 = 9
    N10AGAIN = 10

    #Actions
    REVERSE = auto()
    SKIP = auto()
    SKIPALL = auto()
    DISCARDALL = auto()

    DRAW2 = auto()
    DRAW4 = auto()
    DRAW6 = auto()
    DRAW10 = auto()
    REVERSEDRAW4 = auto()
    REVERSEDRAW8 = auto()
    COLORROULETTE = auto()

    FINALATTACK = auto()
    SUDDENDEATH = auto()

class Card(ABC):
    def __init__(self, color: Color, rank: Rank, effect: Effect, is_wild=False, stack_value=0, points=0):
        self.color = color
        self.rank = rank
        self.is_wild = is_wild

        self.effect = effect
        self.points = points

        # Only use when stacking
        self.stack_value = stack_value
    
    @property
    def is_stackable(self):
        return self.stack_value > 0
    
    def activate(self, game, player):
        self.effect(game, player)

    def __str__(self):
        s = ""
        if self.is_wild:
            s += "WILD "
        else:
            s += f"{self.color.name} "

        s += f"{self.rank.name} "
        return s

