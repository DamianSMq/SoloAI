from no_mercy.model.effects import Effect


class WildEffect(Effect):
    def __call__(self, game, player):
        player.choose_color(game.get_player_observation(player))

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
        color = player.choose_discard_color(game.get_player_observation(player))
        
        cards = []
        for card in player.hand:
            if not card.is_wild and card.color == color:
                cards.append(card)
        
        player.discard(cards)
        game.discard_pile.discard_multiple(cards)
        super().__call__(game, player)
        
class WildSuddenDeathEffect(WildEffect):
    def __call__(self, game, player):
        game.sudden_death()
        super().__call__(game, player)
        
class WildFinalAttackEffect(WildEffect):
    def __call__(self, game, player):
        game.activate_final_attack(player)
        super().__call__(game, player)
