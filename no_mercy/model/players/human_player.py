from no_mercy.model.cards import Color
from no_mercy.model.players import Player


class HumanPlayer(Player):
    def __init__(self, name: str):
        super().__init__(name)
        
    def strategy(self, game):
        pass
    
    def choose_swap_player(self, players: list[Player]) -> Player:
        pass
    
    def choose_color(self) -> Color:
        pass
    
    def choose_discard_color(self) -> Color:
        pass
    
    def choose_roulette_color(self) -> Color:
        pass