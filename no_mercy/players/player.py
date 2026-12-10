from abc import ABC, abstractmethod
from typing import Any

from no_mercy.cards.card import Card


class Player(ABC):
    def __init__(self, name: str):
        self.name = name
        self.hand = []
    
    @property
    def n_cards(self) -> int:
        return len(self.hand)
    
    def draw(self, card: Card):
        self.hand.append(card)
        
    def draw_n(self, cards: list[Card]):
        self.hand.extend(cards)
        
    def remove_from_hand(self, card: Card) -> Card:
        self.hand.remove(card)
        return card
        
    def discard(self, cards: list[Card]) -> list[Card]:
        for card in cards:
            self.hand.remove(card)
        return cards
    
    def playable_cards(self, top_card:Card, stacking=False) -> list[Card]:
        if stacking:
            return [card for card in self.hand if card.stack_value >= top_card.stack_value]
        
        return [card for card in self.hand if card.color == top_card.color or card.rank == top_card.rank]
    
    # Returns, 0
    @abstractmethod
    def strategy(self, game) -> Card | None:
        """Returns a selected card to play or None to draw. Doesn't eliminate the card from the players hand"""
        pass
    
    @abstractmethod
    def choose_swap_player(self, players: list[Player]) -> Player:
        pass
    
    @abstractmethod
    def choose_color(self):
        pass
    
    @abstractmethod
    def choose_discard_color(self):
        pass
    
    @abstractmethod
    def choose_roulette_color(self):
        pass
        
    