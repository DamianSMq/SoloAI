from typing import override

from no_mercy.observations.card_observation import CardObservation
from no_mercy.model.cards.card import Card
from no_mercy.model.cards.enums import Color
from no_mercy.model.effects import WildEffect, WildDrawEffect, WildReverseDrawEffect, WildDiscardAllEffect, WildFinalAttackEffect, WildColorRouletteEffect, WildSuddenDeathEffect


class WildCard(Card):
    def __init__(self, rank: str, effect: WildEffect, stack_value=0):
        super().__init__(Color.RED, rank, effect, is_wild=True, stack_value=stack_value, points=50)
        
    def change_color(self, color: Color):
        self.color = color
    
    @override
    def get_observation(self) -> CardObservation:
        return CardObservation(
            id=self.id,
            color=self.color,
            rank=self.rank,
            is_wild=self.is_wild,
            points=self.points,
            stack_value=self.stack_value,
        )

class WildReverseDraw4Card(WildCard):
    def __init__(self):
        super().__init__('REVERSE DRAW 4', WildReverseDrawEffect(4), 4)

class WildDraw6Card(WildCard):
    def __init__(self):
        super().__init__('DRAW 6', WildDrawEffect(6), 6)

class WildReverseDraw8Card(WildCard):
    def __init__(self):
        super().__init__('REVERSE DRAW 8', WildReverseDrawEffect(8), 8)

class WildDraw10Card(WildCard):
    def __init__(self):
        super().__init__('DRAW 10', WildDrawEffect(10), 10)

class WildColorRouletteCard(WildCard):
    def __init__(self):
        super().__init__('COLOR ROULETTE', WildColorRouletteEffect())

class WildDiscardAllCard(WildCard):
    def __init__(self):
        super().__init__('DISCARD ALL', WildDiscardAllEffect())
        
class WildSuddenDeathCard(WildCard):
    def __init__(self):
        super().__init__('SUDDEN DEATH', WildSuddenDeathEffect())

class WildFinalAttackCard(WildCard):
    def __init__(self):
        super().__init__('FINAL ATTACK', WildFinalAttackEffect())