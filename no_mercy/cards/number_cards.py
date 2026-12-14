from no_mercy.cards.card import Card
from no_mercy.cards.enums import Color
from no_mercy.cards.effects import NoEffect, PassEffect, SwapEffect, AgainEffect


class NumberCard(Card):
    def __init__(self, color: Color, rank: int):
        assert 0 <= rank <= 10

        effect = None
        if rank == 0:
            effect = PassEffect()
        elif rank == 7:
            effect = SwapEffect()
        elif rank == 10:
            effect = AgainEffect()
        else:
            effect = NoEffect()

        super().__init__(color, f'{rank}', effect, points=rank)