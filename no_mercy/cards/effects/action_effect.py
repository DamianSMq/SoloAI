from no_mercy.cards.effects import Effect


class ReverseEffect(Effect):
    def __call__(self, game, player):
        if game.n_active_players <= 2:
            game.skip_turn()
        else:
            game.reverse_direction()

class SkipEffect(Effect):
    def __call__(self, game, player):
        game.skip_turn()

class SkipAllEffect(Effect):
    def __call__(self, game, player):
        for i in range(game.n_active_players - 1):
            game.skip_turn()

class DiscardAllEffect(Effect):
    def __call__(self, game, player):
        pass

class DrawEffect(Effect):
    def __init__(self, cards: int):
        self.cards = cards

    def __call__(self, game, player):
        pass