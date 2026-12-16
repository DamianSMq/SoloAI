from no_mercy.cards import Color
from no_mercy.players import Player


class BotPlayer(Player):
    def __init__(self, name: str):
        super().__init__(name)
    
    def strategy(self, game):
        return None
    
    def choose_swap_player(self, players: list[Player]) -> Player:
        return players[0]
    
    def choose_roulette_color(self) -> Color:
        return Color.RED
    
    def choose_discard_color(self) -> Color:
        return Color.RED
    
    def choose_color(self) -> Color:
        return Color.RED