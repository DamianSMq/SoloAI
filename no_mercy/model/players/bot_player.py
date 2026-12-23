import random

from no_mercy.model.cards import Color
from no_mercy.model.players import Player
from no_mercy.observations import PlayerGameObservation, UnknownPlayerObservation, CardObservation


class BotPlayer(Player):
    def strategy(self, game: PlayerGameObservation) -> CardObservation | None:
        if len(game.playable_cards) == 0:
            return None
        return random.choice(game.playable_cards)

    def choose_swap_player(self, game: PlayerGameObservation) -> UnknownPlayerObservation:
        return random.choice(game.rivals)

    def choose_color(self, game: PlayerGameObservation) -> Color:
        return Color(random.randint(1, 4))

    def choose_discard_color(self, game: PlayerGameObservation) -> Color:
        return Color(random.randint(1, 4))

    def choose_roulette_color(self, game: PlayerGameObservation) -> Color:
        return Color(random.randint(1, 4))