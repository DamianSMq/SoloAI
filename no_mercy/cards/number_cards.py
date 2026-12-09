from no_mercy.cards.card import Card, Color, Value
from no_mercy.cards.effects import NoEffect, PassEffect, SwapEffect, AgainEffect


class NumberCard(Card):
    def __init__(self, color: Color, value: int):
        assert 0 <= value <= 10

        effect = None
        if Value(value) == Value.N0PASS:
            effect = PassEffect()
        elif Value(value) == Value.N7SWAP:
            effect = SwapEffect()
        elif Value(value) == Value.N10AGAIN:
            effect = AgainEffect()
        else:
            effect = NoEffect()

        super().__init__(color, Value(value), effect, points=value)