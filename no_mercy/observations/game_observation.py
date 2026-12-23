from dataclasses import dataclass
from functools import cached_property

from no_mercy.observations.card_observation import CardObservation
from no_mercy.observations.player_observation import UnknownPlayerObservation, PlayerObservation


@dataclass(frozen=True)
class GameObservation:
    top_card: CardObservation
    players: tuple[UnknownPlayerObservation, ...]
    active_players: tuple[UnknownPlayerObservation, ...]
    
    turn: int
    turn_direction: int
    stack_total: int

    @property
    def current_player(self) -> UnknownPlayerObservation:
        return self.players[self.turn]

    @property
    def next_player(self) -> UnknownPlayerObservation:
        return self.players[(self.turn + self.turn_direction) % self.n_players]

    @property
    def next_reverse_player(self) -> UnknownPlayerObservation:
        return self.players[(self.turn + self.turn_direction * -1) % self.n_players]

    @property
    def n_players(self) -> int:
        return len(self.active_players)
    
    @property
    def n_active_players(self) -> int:
        return len(self.active_players)
    
    @property
    def stacking(self):
        return self.stack_total > 0
    
    @cached_property
    def players_hands(self) -> tuple[int, ...]:
        return tuple(player.n_cards for player in self.active_players)
    
@dataclass(frozen=True)
class PlayerGameObservation(GameObservation):
    player: PlayerObservation
    
    @cached_property
    def playable_cards(self) -> list[CardObservation]:
        """Returns all cards in hand that are playable"""
        if self.stacking:
            return [card for card in self.player.hand if card.stack_value >= self.top_card.stack_value]
        
        return [
            card for card in self.player.hand
                if card.is_wild or card.color == self.top_card.color or card.rank == self.top_card.rank
        ]

    @cached_property
    def rivals(self) -> list[UnknownPlayerObservation]:
        """Returns all rivals from the player"""
        return [player for player in self.active_players if player.id != self.player.id]