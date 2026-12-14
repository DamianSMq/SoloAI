from abc import ABC
from enum import Enum, auto
from functools import cache, cached_property

from no_mercy.cards.card_observation import CardObservation
from no_mercy.cards.effects.effect import Effect


class Color(Enum):
    RED = auto()
    YELLOW = auto()
    GREEN = auto()
    BLUE = auto()

class Card(ABC):
    def __init__(self, color: Color, rank: str, effect: Effect, is_wild=False, stack_value=0, points=0):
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
    
    @cache
    def get_observation(self) -> CardObservation:
        return CardObservation(
            color=self.color,
            rank=self.rank,
            is_wild=self.is_wild,
            points=self.points,
            stack_value=self.stack_value,
        )

    def __str__(self):
        s = ""
        if self.is_wild:
            s += "WILD "
        else:
            s += f"{self.color.name} "

        s += f"{self.rank} "
        return s
    
