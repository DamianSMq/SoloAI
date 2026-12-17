from collections import deque

from no_mercy.cards.effects import Effect

# 0s card
class PassEffect(Effect):
    def __call__(self, game, player):
        game.pass_hands()

# 7s card
class SwapEffect(Effect):
    def __call__(self, game, player):
        available_players = game.active_players.copy()
        available_players.remove(player)
        rival = player.choose_swap_player(available_players)
        
        player.hand, rival.hand = rival.hand, player.hand

# 10s card
class AgainEffect(Effect):
    def __call__(self, game, player):
        game.play_again()