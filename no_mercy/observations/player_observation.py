from dataclasses import dataclass, field

from no_mercy.observations.card_observation import CardObservation


@dataclass(frozen=True)
class PlayerObservation:
    name: str
    hand: tuple[CardObservation, ...]
    points: int = field(default=0)
    
    @property
    def n_cards(self) -> int:
        return len(self.hand)

@dataclass(frozen=True)
class UnknownPlayerObservation:
    name: str
    n_cards: int
    points: int = field(default=0)
    