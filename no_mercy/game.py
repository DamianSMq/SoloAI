from enum import Enum

from no_mercy.cards.card import Card
from no_mercy.deck import CardDeck, expanded_deck
from no_mercy.discard_pile import DiscardPile
from no_mercy.players import Player

KNOCKOUT = 25

class PlayDirection(Enum):
    RIGHT = 1
    LEFT = -1


def has_player_won(player: Player) -> bool:
    return player.n_cards == 0

def is_player_knockout(player: Player) -> bool:
    return player.n_cards >= 25


class Game:
    def __init__(self, players: list[Player], deck_type=expanded_deck):
        self.deck = CardDeck(deck_type=deck_type)
        self.discard_pile = DiscardPile()
        
        assert len(players) > 1
        self.players = players
        self.active_players = players.copy()
        self.turn = 0
        self.turn_direction = PlayDirection.RIGHT
        self.skips = 0
        self.again = False
    
    @property
    def n_players(self):
        return len(self.players)
    
    @property
    def n_active_players(self):
        return len(self.active_players)
    
    @property
    def stack(self):
        return self.discard_pile.stack_total
    
    @property
    def stacking(self):
        return self.discard_pile.stacking
    
    def next_turn(self):
        self.turn = (self.turn + PlayDirection.value) % self.n_active_players
    
    def reverse_direction(self):
        self.turn_direction = PlayDirection(self.turn_direction.value * -1)
        
    def skip_turn(self):
        self.turn += 1
        
    def skip_all_turns(self):
        self.turn += self.n_active_players - 1
        
    def play_again(self):
        self.again = True
    
    def game_turn(self):
        player = self.active_players[self.turn]
        
        # Skip turns
        if self.skips > 0:
            self.skips -= 1
            
        # Play normally
        else:
            turn = True
            
            while turn:
                action = player.strategy(self)
                if isinstance(action, Card):
                    if self.discard_pile.can_play(action):
                        card = player.play(action)
                        self.discard_pile.play(card)
                        action.play(self, player)
                        turn = False
                else:
                    if self.stacking:
                        cards = self.deck.draw_n(self.stack)
                        player.draw_n(cards)
                        self.discard_pile.stop_stacking()
                        turn = False
                    else:
                        card = self.deck.draw()
                        player.draw(card)
                    
            
        
        if self.again:
            self.again = False
            return
        self.next_turn()