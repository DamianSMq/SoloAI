from dataclasses import dataclass, field

from no_mercy.model.cards.enums import Color


@dataclass(frozen=True)
class CardObservation:
    id : int
    color: Color
    rank: str
    points: int
    is_wild: bool = field(default=False)
    
    stack_value: int = field(default=0)
    
    @property
    def is_stackable(self) -> bool:
        return self.stack_value > 0