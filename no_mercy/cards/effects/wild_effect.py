from no_mercy.cards.effects import Effect


class WildEffect(Effect):
    def __call__(self, game, player):
        player.choose_color()

class WildDrawEffect(WildEffect):
    def __init__(self, cards: int):
        self.cards = cards

    def __call__(self, game, player):
        super().__call__(game, player)

class WildReverseDrawEffect(WildDrawEffect):
    def __init__(self, cards: int):
        super().__init__(cards)

    def __call__(self, game, player):
        if game.n_active_players <= 2:
            game.skip_turn()
        else:
            game.reverse_direction()
        
        super().__call__(game, player)

class WildColorRouletteEffect(WildEffect):
    def __call__(self, game, player):
        game.activate_roulette()

class WildDiscardAllEffect(WildEffect):
    def __call__(self, game, player):
        super().__call__(game, player)

class WildFinalAttackEffect(WildEffect):
    def __call__(self, game, player):
        super().__call__(game, player)

class WildSuddenDeathEffect(WildEffect):
    def __call__(self, game, player):
        super().__call__(game, player)