from no_mercy.cards.card import Card, Color, Rank
from no_mercy.cards.effects import NoEffect, PassEffect, SwapEffect, AgainEffect


class NumberCard(Card):
    def __init__(self, color: Color, rank: int):
        assert 0 <= rank <= 10

        effect = None
        if Rank(rank) == Rank.N0PASS:
            effect = PassEffect()
        elif Rank(rank) == Rank.N7SWAP:
            effect = SwapEffect()
        elif Rank(rank) == Rank.N10AGAIN:
            effect = AgainEffect()
        else:
            effect = NoEffect()

        super().__init__(color, Rank(rank), effect, points=rank)