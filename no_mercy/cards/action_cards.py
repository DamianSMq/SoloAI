from no_mercy.cards.card import Card, Color, Value
from no_mercy.cards.effects import Effect, ReverseEffect, SkipEffect, SkipAllEffect, DrawEffect, DiscardAllEffect


class ActionCard(Card):
    def __init__(self, color: Color, value: Value, effect: Effect, stack_value=0):
        super().__init__(color, value, effect, stack_value=stack_value, points=20)

class ReversedCard(ActionCard):
    def __init__(self, color: Color):
        super().__init__(color, Value.REVERSE, ReverseEffect())

class SkipCard(ActionCard):
    def __init__(self, color: Color):
        super().__init__(color, Value.SKIP, SkipEffect())

class SkipAllCard(ActionCard):
    def __init__(self, color: Color):
        super().__init__(color, Value.SKIPALL, SkipAllEffect())

class DiscardAllCard(ActionCard):
    def __init__(self, color: Color):
        super().__init__(color, Value.DISCARDALL, DiscardAllEffect())

class Draw2Card(ActionCard):
    def __init__(self, color: Color):
        super().__init__(color, Value.DRAW2, DrawEffect(2), 2)

class Draw4Card(ActionCard):
    def __init__(self, color: Color):
        super().__init__(color, Value.DRAW4, DrawEffect(4), 4)
