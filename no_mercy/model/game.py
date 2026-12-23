import random
from collections import deque
from enum import Enum

from no_mercy.model.cards import Color, Card, NumberCard
from no_mercy.model.deck import CardDeck
from no_mercy.model.discard_pile import DiscardPile
from no_mercy.observations import GameObservation, PlayerGameObservation, CardObservation
from no_mercy.model.players import Player

KNOCKOUT = 25
KNOCKOUT_POINTS = 250
OBJECTIVE_POINTS = 1000

class PlayDirection(Enum):
    RIGHT = 1
    LEFT = -1


def has_player_won(player: Player) -> bool:
    return player.n_cards == 0

def is_player_knockout(player: Player) -> bool:
    return player.n_cards >= KNOCKOUT

def swap_hands(player1: Player, player2: Player):
    player1.hand, player2.hand = player2.hand, player1.hand
    
def calculate_points_on_hand(player) -> int:
    points = 0
    for card in player.hand:
        points += card.points
        
    return points


class Game:
    def __init__(self, players: list[Player], deck:CardDeck):
        self.deck = deck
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
        self.final_attack = False
        self.attack_power = 0
        self.attacking_player:Player = None
        
        self.game_over = False
    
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
        self.turn = (self.turn + self.turn_direction.value) % self.n_active_players
        
    def restock(self):
        self.deck.restock(self.discard_pile.pile)
        
    def has_won(self, player) -> bool:
        if player in self.active_players:
            return self.n_active_players == 1 or player.n_cards == 0
        return False
    
    ### SPECIAL RULES ###
    def pass_hands(self):
        players = self.active_players
        
        hands = deque(p.hand for p in players)
        hands.rotate(self.turn_direction.value)
        
        for p, hand in zip(players, hands):
            p.hand = hand
    
    def reverse_direction(self):
        self.turn_direction = PlayDirection(self.turn_direction.value * -1)
        
    def skip_turn(self):
        self.skips += 1
        
    def skip_all_turns(self):
        self.skips += self.n_active_players - 1
        
    def play_again(self):
        self.again = True
    
    def draw_stack(self) -> list[Card]:
        """Draws the number of cards from the stack and returns them. Resets the stack to 0"""
        if len(self.deck) <= self.stack_total:
            self.restock()
        cards = self.deck.draw_n(self.stack_total)
        self.stack_total = 0
        return cards
        
    def activate_roulette(self):
        self.color_roulette = True
    
    def draw_until_color(self, color: Color) -> list[Card]:
        """Draws cards from the deck until the selected color (wild cards don't count). Returns a list of cards"""
        cards = []
        while True:
            if len(self.deck) <= 2:
                self.restock()
            card = self.deck.draw()
            cards.append(card)
            if not card.is_wild and card.color == color:
                break
        return cards
    
    def sudden_death(self):
        for player in self.active_players:
            cards_to_draw = (KNOCKOUT - 1) - player.n_cards
            if len(self.deck) <= cards_to_draw:
                self.restock()
            cards = self.deck.draw_n(cards_to_draw)
            player.add_n_to_hand(cards)
        
    def activate_final_attack(self, player: Player):
        self.final_attack = True
        self.attacking_player = player
        
        for card in player.hand:
            if isinstance(card, NumberCard):
                continue
            self.attack_power += 1
            
    def resolve_final_attack(self, target_player: Player):
        if self.attack_power < 7:
            self.draw(target_player, self.attack_power)
        else:
            self.draw(target_player, KNOCKOUT)
            
            for player in self.active_players:
                if player is target_player or player is self.attacking_player:
                    continue
                self.draw(player, KNOCKOUT)
                if is_player_knockout(player):
                    self.knockout(player)
                
        self.attack_power = 0
        self.attacking_player = None
        self.final_attack = False
    
    def knockout(self, player: Player):
        """Eliminates a player from the game. Also empties it's hand to the discard pile"""
        if player is self.active_player:
            self.knockout_current_player()
            return
        
        hand = player.clear_hand()
        self.discard_pile.discard_multiple(hand)
        
        # Reasigning turn index
        active_player = self.active_player
        self.active_players.remove(player)
        self.turn = self.active_players.index(active_player)
      
    def knockout_current_player(self):
        """Eliminates the current player from the game (active players). Also empties its hand"""
        player = self.active_players[self.turn]
        hand = player.clear_hand()
        self.discard_pile.discard_multiple(hand)
        
        self.active_players.pop(self.turn)
        
        # If the direction is right, the turn goes to the turn-1. On the other case, the turn doesnt move.
        if self.turn_direction == PlayDirection.RIGHT:
            self.turn -= 1
        self.turn %= self.n_active_players
    
    ### PLAYING ###
    def start(self):
        self.deck.shuffle()
        
        self.turn = random.randint(0, self.n_active_players - 1)
        
        for i in range(7):
            for player in self.active_players:
                card = self.deck.draw()
                player.add_to_hand(card)
        
        while True:
            card = self.deck.draw()
            self.discard_pile.play(card)
            if isinstance(card, NumberCard):
                break
    
    def can_play(self, card: Card) -> bool:
        # Stacking
        if self.stacking:
            return card.stack_value >= self.discard_pile.top_card.stack_value
        
        # Playing normal
        return card.is_wild or self.discard_pile.top_card.color == card.color or self.discard_pile.top_card.rank == card.rank
    
    def playable_cards(self, player: Player) -> list[Card]:
        return [card for card in player.hand if self.can_play(card)]
    
    def play(self, card: Card, player: Player):
        if not self.can_play(card):
            raise ValueError("Can't play card")
        
        player.remove_from_hand(card)
        self.discard_pile.play(card)
        
        # Activate effect if possible
        card.activate(self, player)
        
        # Stacking if possible
        self.stack_total += card.stack_value
    
    def draw(self, player: Player, n=1):
        """Adds n cards from the deck to the player's hand"""
        if len(self.deck) <= n:
            self.restock()
        cards = self.deck.draw_n(n)
        player.add_n_to_hand(cards)
    
    def draw_until_playable(self, player):
        """The selected player will draw cards until can play or is knocked out"""
        while True:
            if len(self.deck) <= 1:
                self.restock()
            card = self.deck.draw()
            player.add_to_hand(card)
            if is_player_knockout(player):
                break
            if self.can_play(card):
                self.play(card, player)
                break
    
    ### OBSERVATIONS ###
    def get_observation(self) -> GameObservation:
        return GameObservation(
            top_card=self.discard_pile.top_card.get_observation(),
            players=tuple(player.get_unknown_observation() for player in self.players),
            active_players=tuple(player.get_unknown_observation() for player in self.active_players),
            turn=self.turn,
            turn_direction=self.turn_direction.value,
            stack_total=self.stack_total,
        )
    
    def get_player_observation(self, player: Player) -> PlayerGameObservation:
        return PlayerGameObservation(
            player=player.get_observation(),
            top_card=self.discard_pile.top_card.get_observation(),
            players=tuple(player.get_unknown_observation() for player in self.players),
            active_players=tuple(player.get_unknown_observation() for player in self.active_players),
            turn=self.turn,
            turn_direction=self.turn_direction.value,
            stack_total=self.stack_total,
        )
    
    ### GAME TURN ###
    def play_turn(self) -> bool:
        if self.game_over:
            return True
        
        player = self.active_player
        
        # Skip turns
        if self.skips > 0:
            self.skips -= 1
        
        # Color roulette
        elif self.color_roulette:
            color = player.choose_roulette_color(self.get_player_observation(player))
            cards = self.draw_until_color(color)
            player.add_n_to_hand(cards)
            self.color_roulette = False
        
        # Final attack
        elif self.final_attack:
            self.resolve_final_attack(player)
            
        # Play normally
        else:
            draw = False
            while True:
                game_obs = self.get_player_observation(player)
                action = player.strategy(game_obs)
                if isinstance(action, CardObservation):
                    card = next((card for card in player.hand if card.id == action.id), None)
                    if self.can_play(card):
                        self.play(card, player)
                        break
                elif action is None:
                    draw = True
                    break
                
            # Choosing to draw
            if draw:
                if self.stacking:
                    cards = self.draw_stack()
                    player.add_n_to_hand(cards)
                else:
                    self.draw_until_playable(player)
                    
        
        # Winning and loosing conditions
        if has_player_won(player):
            self.game_over = True
            return True
        elif is_player_knockout(player):
            self.knockout_current_player()
        
        if self.n_active_players == 1:
            self.game_over = True
            return True
        
        # Next turn
        self.next_turn()
        return False
    
    ### POINTS ###
    def calculate_game_points(self):
        if not self.game_over:
            return
        
        winner_points = 0
        winner = self.active_player
        
        for player in self.active_players:
            if player is winner:
                continue
            points = calculate_points_on_hand(player)
            player.add_points(points)
            winner_points += points
            
        winner_points += (self.n_players -self.n_active_players) * KNOCKOUT_POINTS
        winner.add_points(winner_points)
        