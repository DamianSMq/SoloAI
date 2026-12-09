from enum import Enum

from no_mercy.deck import CardDeck, expanded_deck
from no_mercy.discard_pile import DiscardPile
from no_mercy.players.player import Player

class PlayDirection(Enum):
    RIGHT = 1
    LEFT = -1

class Game:
    def __init__(self, players: list[Player], deck_type=expanded_deck()):
        self.deck = CardDeck(deck_type=deck_type)
        self.discard_pile = DiscardPile()
        
        assert len(players) > 1
        self.players = players
        self.turn = 0
        self.turn_direction = PlayDirection.RIGHT
    
    @property
    def n_players(self):
        return len(self.players)
    
    def next_turn(self):
        self.turn = (self.turn + PlayDirection.value) % self.n_players
    
    def reverse_direction(self):
        self.turn_direction.value *= -1