from abc import ABC, abstractmethod
from typing import Any

from no_mercy.cards.card import Card
from no_mercy.observations import PlayerObservation, UnknownPlayerObservation


class Player(ABC):
    def __init__(self, name: str):
        self.name = name
        self.hand:list[Card] = []
        self.points = 0
    
    @property
    def n_cards(self) -> int:
        return len(self.hand)
    
    def add_points(self, points: int):
        self.points += points
        
    def add_to_hand(self, card: Card):
        """Adds a card to hand"""
        self.hand.append(card)
        
    def add_n_to_hand(self, cards: list[Card]):
        """Adds cards to the hand"""
        self.hand.extend(cards)
        
    def remove_from_hand(self, card: Card) -> Card:
        """Removes the card from the hand and returns it"""
        self.hand.remove(card)
        return card
        
    def discard(self, cards: list[Card]) -> list[Card]:
        """Removes cards from hand and returns them"""
        for card in cards:
            self.hand.remove(card)
        return cards
    
    def playable_cards(self, top_card:Card, stacking=False) -> list[Card]:
        """Returns all cards in hand that are playable"""
        if stacking:
            return [card for card in self.hand if card.stack_value >= top_card.stack_value]
        
        return [card for card in self.hand if card.color == top_card.color or card.rank == top_card.rank]
    
    def clear_hand(self) -> list[Card]:
        """Removes all cards from the hand and returns them"""
        hand = self.hand[:]
        self.hand.clear()
        return hand
    
    def get_observation(self) -> PlayerObservation:
        return PlayerObservation(
            name=self.name,
            hand=tuple(card.get_observation() for card in self.hand),
            points=self.points
        )
    
    def get_unknown_observation(self) -> UnknownPlayerObservation:
        return UnknownPlayerObservation(
            name=self.name,
            n_cards=self.n_cards,
            points=self.points
        )
    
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
        
    