import random

from no_mercy.model.cards import Color
from no_mercy.observations import PlayerGameObservation
from no_mercy.strategies.strategy import Strategy


class FullRandomStrategy(Strategy):
    def choose_card(self, observation: PlayerGameObservation) -> int | None:
        playable_cards = observation.playable_cards
        if len(playable_cards) == 0:
            return None
        card = random.choice(playable_cards)
        return card.id
    
    def choose_swap_player(self, observation: PlayerGameObservation) -> int:
        pass
    
    def choose_color(self, observation: PlayerGameObservation) -> Color:
        pass
    
    def choose_discard_color(self, observation: PlayerGameObservation) -> Color:
        pass
    
    def choose_roulette_color(self, observation: PlayerGameObservation) -> Color:
        pass