from no_mercy.model.cards import Color, Card
from no_mercy.model.players import Player
from no_mercy.observations import UnknownPlayerObservation, PlayerGameObservation, CardObservation


class HumanPlayer(Player):
    def strategy(self, game: PlayerGameObservation) -> CardObservation | None:
        pass

    def choose_swap_player(self, game: PlayerGameObservation) -> UnknownPlayerObservation:
        pass

    def choose_color(self, game: PlayerGameObservation) -> Color:
        pass

    def choose_discard_color(self, game: PlayerGameObservation) -> Color:
        pass

    def choose_roulette_color(self, game: PlayerGameObservation) -> Color:
        pass