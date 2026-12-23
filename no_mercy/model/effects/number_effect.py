from no_mercy.model.effects import Effect

# 0s card
class PassEffect(Effect):
    def __call__(self, game, player):
        game.pass_hands()

# 7s card
class SwapEffect(Effect):
    def __call__(self, game, player):
        game_obs = game.get_player_observation(player)
        while True:
            rival_obs = player.choose_swap_player(game_obs)

            if rival_obs.id == player.id:
                continue

            rival = next((p for p in game.active_players if p.id == rival_obs.id), None)
            break

        player.hand, rival.hand = rival.hand, player.hand

# 10s card
class AgainEffect(Effect):
    def __call__(self, game, player):
        game.play_again()