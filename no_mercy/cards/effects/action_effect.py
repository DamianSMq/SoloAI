from no_mercy.cards.effects import Effect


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