from enum import Enum, auto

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
    def __init__(self, color: Color, value: Value, is_wild = False):
        self.color = color
        self.value = value
        self.is_wild = is_wild

        self.points = 20
        if value.value < 11:
            self.points = value.value
        elif is_wild:
            self.points = 50

    def __str__(self):
        s = ""
        if self.is_wild:
            s += "WILD "
        else:
            s += f"{self.color.name} "

        s += f"{self.value.name} "
        return s


