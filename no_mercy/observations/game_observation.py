from dataclasses import dataclass
from functools import cached_property

from no_mercy.observations.card_observation import CardObservation
from no_mercy.observations.player_observation import UnknownPlayerObservation, PlayerObservation


@dataclass(frozen=True)
class GameObservation:
    top_card: CardObservation
    active_players: tuple[UnknownPlayerObservation, ...]
    
    turn: int
    turn_direction: int
    stack_total: int
    
    @property
    def stacking(self):
        return self.stack_total > 0
    
    @cached_property
    def players_hands(self) -> tuple[int, ...]:
        return tuple(player.n_cards for player in self.active_players)
    
@dataclass(frozen=True)
class PlayerGameObservation(GameObservation):
    current_player: PlayerObservation