from enum import Enum

from no_mercy.deck import CardDeck, expanded_deck
from no_mercy.discard_pile import DiscardPile
from no_mercy.players import Player

class PlayDirection(Enum):
    RIGHT = 1
    LEFT = -1


def has_player_won(player: Player) -> bool:
    return player.n_cards == 0

def is_player_knockout(player: Player) -> bool:
    return player.n_cards >= 25


class Game:
    def __init__(self, players: list[Player], deck_type=expanded_deck()):
        self.deck = CardDeck(deck_type=deck_type)
        self.discard_pile = DiscardPile()
        
        assert len(players) > 1
        self.players = players
        self.active_players = players.copy()
        self.turn = 0
        self.turn_direction = PlayDirection.RIGHT
    
    @property
    def n_players(self):
        return len(self.players)
    
    @property
    def n_active_players(self):
        return len(self.active_players)
    
    def next_turn(self):
        self.turn = (self.turn + PlayDirection.value) % self.n_active_players
    
    def reverse_direction(self):
        self.turn_direction.value *= -1
        
    def skip_turn(self):
        self.turn = (self.turn + PlayDirection.value) % self.n_active_players
    
    def game_turn(self):
        player = self.active_players[self.turn]
        
        