import random

from no_mercy.model.cards import Color
from no_mercy.model.players import Player


class BotPlayer(Player):
    def __init__(self, name: str):
        super().__init__(name)
    
    def strategy(self, game):
        playable_cards = game.playable_cards(self)
        if len(playable_cards) == 0:
            return None
        return random.choice(playable_cards)
    
    def choose_swap_player(self, players: list[Player]) -> Player:
        return random.choice(players)
    
    def choose_roulette_color(self) -> Color:
        return Color(random.randint(1,4))
    
    def choose_discard_color(self) -> Color:
        return Color(random.randint(1,4))
    
    def choose_color(self) -> Color:
        return Color(random.randint(1,4))