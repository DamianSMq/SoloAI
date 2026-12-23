from abc import ABC, abstractmethod
from itertools import count

from no_mercy.model.cards import Color
from no_mercy.model.cards.card import Card
from no_mercy.observations import PlayerObservation, UnknownPlayerObservation, CardObservation, PlayerGameObservation


class Player(ABC):
    _id_counter = count(1)
    def __init__(self, name: str):
        self.id = next(Player._id_counter)
        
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
    
    def clear_hand(self) -> list[Card]:
        """Removes all cards from the hand and returns them"""
        hand = self.hand[:]
        self.hand.clear()
        return hand
    
    def get_observation(self) -> PlayerObservation:
        return PlayerObservation(
            id=self.id,
            name=self.name,
            hand=tuple(card.get_observation() for card in self.hand),
            points=self.points
        )
    
    def get_unknown_observation(self) -> UnknownPlayerObservation:
        return UnknownPlayerObservation(
            id=self.id,
            name=self.name,
            n_cards=self.n_cards,
            points=self.points
        )

    # --- PLAYER PLAYING ---
    @abstractmethod
    def strategy(self, game: PlayerGameObservation) -> CardObservation | None:
        """Returns a selected card to play or None to draw. Doesn't eliminate the card from the players hand"""
        pass
    
    @abstractmethod
    def choose_swap_player(self, game: PlayerGameObservation) -> UnknownPlayerObservation:
        """Returns the player to swap hands to play or None to draw. Doesn't eliminate the card from the players hand"""
        pass
    
    @abstractmethod
    def choose_color(self, game: PlayerGameObservation) -> Color:
        pass
    
    @abstractmethod
    def choose_discard_color(self, game: PlayerGameObservation) -> Color:
        pass
    
    @abstractmethod
    def choose_roulette_color(self, game: PlayerGameObservation) -> Color:
        pass
        
    