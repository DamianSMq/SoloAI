from dataclasses import dataclass


from no_mercy.cards.card import Card
from no_mercy.players import Player


@dataclass(frozen=True)
class GameObservation:
    top_card: Card
    active_players: tuple[Player, ...]
    
    turn_direction: int
    stack_total: int
    
    player_hand_counts: tuple[int, ...]
    
    @property
    def stacking(self):
        return self.stack_total > 0