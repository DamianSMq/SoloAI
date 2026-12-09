from no_mercy.cards.card import Card, Color, Value
from no_mercy.cards.effects import WildEffect, WildDrawEffect, WildReverseDrawEffect, WildDiscardAllEffect, WildFinalAttackEffect, WildColorRouletteEffect, WildSuddenDeathEffect


class WildCard(Card):
    def __init__(self, value: Value, effect: WildEffect, stack_value=0):
        super().__init__(Color.RED, value, effect, is_wild=True, stack_value=stack_value, points=50)

class WildReverseDraw4Card(WildCard):
    def __init__(self):
        super().__init__(Value.REVERSEDRAW4, WildReverseDrawEffect(4), 4)

class WildDraw6Card(WildCard):
    def __init__(self):
        super().__init__(Value.DRAW6, WildDrawEffect(6), 6)

class WildReverseDraw8Card(WildCard):
    def __init__(self):
        super().__init__(Value.REVERSEDRAW8, WildReverseDrawEffect(8), 8)

class WildDraw10Card(WildCard):
    def __init__(self):
        super().__init__(Value.DRAW10, WildDrawEffect(10), 10)

class WildColorRouletteCard(WildCard):
    def __init__(self):
        super().__init__(Value.COLORROULETTE, WildColorRouletteEffect())

class WildSuddenDeathCard(WildCard):
    def __init__(self):
        super().__init__(Value.SUDDENDEATH, WildSuddenDeathEffect())

class WildDiscardAllCard(WildCard):
    def __init__(self):
        super().__init__(Value.DISCARDALL, WildDiscardAllEffect())

class WildFinalAttackCard(WildCard):
    def __init__(self):
        super().__init__(Value.FINALATTACK, WildFinalAttackEffect())