from abc import ABC
from functools import cache
from itertools import count

from no_mercy.cards.enums import Color
from no_mercy.observations import CardObservation
from no_mercy.cards.effects.effect import Effect

class Card(ABC):
    _id_counter = count(1)
    
    def __init__(self, color: Color, rank: str, effect: Effect, is_wild=False, stack_value=0, points=0):
        self.id = next(Card._id_counter)
        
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
            id=self.id,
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
    
