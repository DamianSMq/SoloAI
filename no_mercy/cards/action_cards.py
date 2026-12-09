from no_mercy.cards.card import Card, Color, Rank
from no_mercy.cards.effects import Effect, ReverseEffect, SkipEffect, SkipAllEffect, DrawEffect, DiscardAllEffect


class ActionCard(Card):
    def __init__(self, color: Color, rank: Rank, effect: Effect, stack_value=0):
        super().__init__(color, rank, effect, stack_value=stack_value, points=20)

class ReversedCard(ActionCard):
    def __init__(self, color: Color):
        super().__init__(color, Rank.REVERSE, ReverseEffect())

class SkipCard(ActionCard):
    def __init__(self, color: Color):
        super().__init__(color, Rank.SKIP, SkipEffect())

class SkipAllCard(ActionCard):
    def __init__(self, color: Color):
        super().__init__(color, Rank.SKIPALL, SkipAllEffect())

class DiscardAllCard(ActionCard):
    def __init__(self, color: Color):
        super().__init__(color, Rank.DISCARDALL, DiscardAllEffect())

class Draw2Card(ActionCard):
    def __init__(self, color: Color):
        super().__init__(color, Rank.DRAW2, DrawEffect(2), 2)

class Draw4Card(ActionCard):
    def __init__(self, color: Color):
        super().__init__(color, Rank.DRAW4, DrawEffect(4), 4)
