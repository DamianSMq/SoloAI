from no_mercy.model.cards.card import Card
from no_mercy.model.cards.enums import Color
from no_mercy.model.effects import Effect, ReverseEffect, SkipEffect, SkipAllEffect, DrawEffect, DiscardAllEffect


class ActionCard(Card):
    def __init__(self, color: Color, rank: str, effect: Effect, stack_value=0):
        super().__init__(color, rank, effect, stack_value=stack_value, points=20)

class ReversedCard(ActionCard):
    def __init__(self, color: Color):
        super().__init__(color, 'REVERSE', ReverseEffect())

class SkipCard(ActionCard):
    def __init__(self, color: Color):
        super().__init__(color, 'SKIP', SkipEffect())

class SkipAllCard(ActionCard):
    def __init__(self, color: Color):
        super().__init__(color, 'SKIP ALL', SkipAllEffect())

class DiscardAllCard(ActionCard):
    def __init__(self, color: Color):
        super().__init__(color, 'DISCARD ALL', DiscardAllEffect())

class Draw2Card(ActionCard):
    def __init__(self, color: Color):
        super().__init__(color, 'DRAW 2', DrawEffect(2), 2)

class Draw4Card(ActionCard):
    def __init__(self, color: Color):
        super().__init__(color, 'DRAW 4', DrawEffect(4), 4)
