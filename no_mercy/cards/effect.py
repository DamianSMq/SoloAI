from abc import ABC, abstractmethod

class Effect(ABC):
    @abstractmethod
    def __call__(self, game, player):
        pass

# Normal number cards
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

# Action cards
class ReverseEffect(Effect):
    def __call__(self, game, player):
        pass

class SkipEffect(Effect):
    def __call__(self, game, player):
        pass

class SkipAllEffect(Effect):
    def __call__(self, game, player):
        pass

class DiscardAllEffect(Effect):
    def __call__(self, game, player):
        pass

class DrawEffect(Effect):
    def __init__(self, cards: int):
        self.cards = cards

    def __call__(self, game, player):
        pass

# Wild cards
class WildEffect(Effect):
    def __call__(self, game, player):
        pass

class WildDrawEffect(WildEffect):
    def __init__(self, cards: int):
        self.cards = cards

    def __call__(self, game, player):
        pass

class WildReverseDrawEffect(WildDrawEffect):
    def __init__(self, cards: int):
        super().__init__(cards)

    def __call__(self, game, player):
        pass

class WildColorRouletteEffect(WildEffect):
    def __call__(self, game, player):
        pass

class WildDiscardAllEffect(WildEffect):
    def __call__(self, game, player):
        pass

class WildFinalAttackEffect(WildEffect):
    def __call__(self, game, player):
        pass

class WildSuddenDeathEffect(WildEffect):
    def __call__(self, game, player):
        pass
