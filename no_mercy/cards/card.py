from enum import Enum, auto

from no_mercy.cards.effect import Effect


class Color(Enum):
    RED = auto()
    YELLOW = auto()
    GREEN = auto()
    BLUE = auto()

class Value(Enum):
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

class Card:
    def __init__(self, color: Color, value: Value, effect: Effect, is_wild = False):
        self.color = color
        self.value = value
        self.is_wild = is_wild

        self.effect = effect

        self.points = 20
        if value.value < 11:
            self.points = value.value
        elif is_wild:
            self.points = 50

        # Only use when stacking
        self.stack_value = 0
        if value == Value.DRAW2:
            self.stack_value = 2
        elif value == Value.DRAW4 or value == Value.REVERSEDRAW4:
            self.stack_value = 4
        elif value == Value.DRAW6:
            self.stack_value = 10
        elif value == Value.REVERSEDRAW8:
            self.stack_value = 8
        elif value == Value.DRAW10:
            self.stack_value = 10

    def play(self, game, player):
        pass

    def __str__(self):
        s = ""
        if self.is_wild:
            s += "WILD "
        else:
            s += f"{self.color.name} "

        s += f"{self.value.name} "
        return s

