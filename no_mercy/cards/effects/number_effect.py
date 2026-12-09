# Normal number cards
from no_mercy.cards.effects import Effect


class NoEffect(Effect):
    def __call__(self, game, player):
        pass

# 0s card
class PassEffect(Effect):
    def __call__(self, game, player):
        pass

# 7s card
class SwapEffect(Effect):
    def __call__(self, game, player):
        pass

# 10s card
class AgainEffect(Effect):
    def __call__(self, game, player):
        pass