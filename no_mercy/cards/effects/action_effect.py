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
        game.skip_all_turns()

class DiscardAllEffect(Effect):
    def __call__(self, game, player):
        color = game.discard_pile.top_card.color
        
        cards = []
        for card in player.hand:
            if not cards.is_wild and card.color == color:
                cards.append(card)
        
        player.discard(cards)
        game.discard_pile.discard_multiple(cards)
        

class DrawEffect(Effect):
    def __init__(self, cards: int):
        self.cards = cards

    def __call__(self, game, player):
        pass