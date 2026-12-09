from no_mercy.players import Player


class HumanPlayer(Player):
    def __init__(self, name: str):
        super().__init__(name)
        
    def strategy(self, game):
        pass
    
    def choose_swap_player(self, players: list[Player]) -> Player:
        pass