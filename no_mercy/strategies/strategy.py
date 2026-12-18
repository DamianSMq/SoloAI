from abc import ABC, abstractmethod

from no_mercy.cards import Color
from no_mercy.observations import PlayerGameObservation, GameObservation


class Strategy(ABC):

    @abstractmethod
    def choose_card(self, observation: PlayerGameObservation) -> int | None:
        """Returns the ID of the card to play, or None to draw."""
        pass

    @abstractmethod
    def choose_swap_player(self, observation: PlayerGameObservation) -> int:
        """Returns the ID of the player to swap hands with."""
        pass

    @abstractmethod
    def choose_color(self,observation: PlayerGameObservation) -> Color:
        pass

    @abstractmethod
    def choose_discard_color(self, observation: PlayerGameObservation) -> Color:
        pass

    @abstractmethod
    def choose_roulette_color(self, observation: PlayerGameObservation) -> Color:
        pass