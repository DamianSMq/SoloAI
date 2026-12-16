from enum import Enum

from no_mercy.cards import Color, Card
from no_mercy.deck import CardDeck, expanded_deck
from no_mercy.discard_pile import DiscardPile
from no_mercy.observations import GameObservation, PlayerGameObservation
from no_mercy.players import Player

KNOCKOUT = 25
OBJECTIVE_POINTS = 1000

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
        
        self.stack_total = 0
        self.color_roulette = False
    
    @property
    def n_players(self) -> int:
        return len(self.players)
    
    @property
    def n_active_players(self) -> int:
        return len(self.active_players)
    
    @property
    def stacking(self) -> bool:
        return self.stack_total > 0
    
    @property
    def active_player(self) -> Player:
        return self.active_players[self.turn]
    
    ### NORMAL RULES ###
    def next_turn(self):
        if self.again:
            self.again = False
            return
        self.turn = (self.turn + PlayDirection.value) % self.n_active_players
        
    def restock(self):
        self.deck.restock(self.discard_pile.pile)
    
    ### SPECIAL RULES ###
    def reverse_direction(self):
        self.turn_direction = PlayDirection(self.turn_direction.value * -1)
        
    def skip_turn(self):
        self.skips += 1
        
    def skip_all_turns(self):
        self.skips += self.n_active_players - 1
        
    def play_again(self):
        self.again = True
        
    def stop_stacking(self):
        self.stack_total = 0
        
    def activate_roulette(self):
        self.color_roulette = True
    
    def draw_until_color(self, color: Color) -> list[Card]:
        cards = []
        while True:
            card = self.deck.draw()
            cards.append(card)
            if not card.is_wild and card.color == color:
                break
        return cards
    
    def has_won(self, player) -> bool:
        if player in self.active_players:
            return self.n_active_players == 1 or player.n_cards == 0
        return False
        
    def knockout(self, player: Player):
        """Eliminates the player from the game (active players). Also empties its hand"""
        hand = player.clear_hand()
        self.discard_pile.discard_multiple(hand)
        
        self.active_players.remove(player)
        
        # If the direction is right, the turn goes to the turn-1. On the other case, the turn doesnt move.
        if self.turn_direction == PlayDirection.RIGHT:
            self.turn = (self.turn - 1) % self.n_active_players
    
    ### PLAYING ###
    def can_play(self, card: Card) -> bool:
        # Stacking
        if self.stacking:
            return card.stack_value >= self.discard_pile.top_card.stack_value
        
        # Playing normal
        return card.is_wild or self.discard_pile.top_card.color == card.color or self.discard_pile.top_card.rank == card.rank
    
    def play(self, card: Card, player: Player):
        if not self.can_play(card):
            raise ValueError("Can't play card")
        
        player.remove_from_hand(card)
        self.discard_pile.play(card)
        
        # Activate effect if possible
        card.activate(self, player)
        
        # Stacking if possible
        self.stack_total += card.stack_value
    
    def draw_until_can_play(self) -> list[Card]:
        cards = []
        while True:
            card = self.deck.draw()
            cards.append(card)
            if self.can_play(card):
                break
        return cards
        
        
    def draw_stack(self, player: Player):
        if len(self.discard_pile) <= self.stack_total:
            self.restock()
        cards = self.deck.draw_n(self.stack_total)
        player.add_n_to_hand(cards)
        self.stack_total = 0
    
    ### OBSERVATIONS ###
    def get_observation(self) -> GameObservation:
        return GameObservation(
            top_card=self.discard_pile.top_card.get_observation(),
            active_players=tuple(player.get_unknown_observation() for player in self.active_players),
            turn=self.turn,
            turn_direction=self.turn_direction.value,
            stack_total=self.stack_total,
        )
    
    def get_player_observation(self, player: Player) -> PlayerGameObservation:
        return PlayerGameObservation(
            current_player=player.get_observation(),
            top_card=self.discard_pile.top_card.get_observation(),
            active_players=tuple(player.get_unknown_observation() for player in self.active_players),
            turn=self.turn,
            turn_direction=self.turn_direction.value,
            stack_total=self.stack_total,
        )
    
    ### GAME TURN ###
    def game_turn(self) -> bool:
        player = self.active_players[self.turn]
        
        # Skip turns
        if self.skips > 0:
            self.skips -= 1
        
        # Color roulette
        elif self.color_roulette:
            color = player.choose_roulette_color()
            cards = self.draw_until_color(color)
            player.add_n_to_hand(cards)
            self.color_roulette = False
            
        # Play normally
        else:
            turn = True
            game_observation = self.get_player_observation(player)
            
            # Revisar esta parte
            while turn:
                action = player.strategy(game_observation)
                if isinstance(action, Card):
                    if self.can_play(action):
                        self.play(action, player)
                        turn = False
                else:
                    if self.stacking:
                        self.draw_stack(player)
                        turn = False
                    else:
                        card = self.deck.draw()
                        player.add_to_hand(card)
        
        # Winning and loosing conditions
        if has_player_won(player):
            return True
        elif is_player_knockout(player):
            self.knockout(player)
        
        if self.n_active_players == 1:
            return True
        
        # Next turn
        self.next_turn()
        return False