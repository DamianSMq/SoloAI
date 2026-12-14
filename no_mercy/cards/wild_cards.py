from no_mercy.cards.card import Card, Color, Rank
from no_mercy.cards.effects import WildEffect, WildDrawEffect, WildReverseDrawEffect, WildDiscardAllEffect, WildFinalAttackEffect, WildColorRouletteEffect, WildSuddenDeathEffect


class WildCard(Card):
    def __init__(self, rank: Rank, effect: WildEffect, stack_value=0):
        super().__init__(Color.RED, rank, effect, is_wild=True, stack_value=stack_value, points=50)
        
    def change_color(self, color: Color):
        self.color = color

class WildReverseDraw4Card(WildCard):
    def __init__(self):
        super().__init__(Rank.REVERSEDRAW4, WildReverseDrawEffect(4), 4)

class WildDraw6Card(WildCard):
    def __init__(self):
        super().__init__(Rank.DRAW6, WildDrawEffect(6), 6)

class WildReverseDraw8Card(WildCard):
    def __init__(self):
        super().__init__(Rank.REVERSEDRAW8, WildReverseDrawEffect(8), 8)

class WildDraw10Card(WildCard):
    def __init__(self):
        super().__init__(Rank.DRAW10, WildDrawEffect(10), 10)

class WildColorRouletteCard(WildCard):
    def __init__(self):
        super().__init__(Rank.COLORROULETTE, WildColorRouletteEffect())

class WildSuddenDeathCard(WildCard):
    def __init__(self):
        super().__init__(Rank.SUDDENDEATH, WildSuddenDeathEffect())

class WildDiscardAllCard(WildCard):
    def __init__(self):
        super().__init__(Rank.DISCARDALL, WildDiscardAllEffect())

class WildFinalAttackCard(WildCard):
    def __init__(self):
        super().__init__(Rank.FINALATTACK, WildFinalAttackEffect())