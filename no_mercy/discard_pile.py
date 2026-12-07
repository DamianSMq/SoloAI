from collections import deque

from no_mercy.cards.card import Card


class DiscardPile:
    def __init__(self):
        self.pile = deque()
        self.stacking = False
        self.stack_total = 0

    def top_card(self) -> Card:
        return self[-1]

    def can_play(self, card: Card) -> bool:
        if self.stacking and self.top_card().stack_value <= card.stack_value:
            return True

        elif card.is_wild or self.top_card().color == card.color or self.top_card().value == card.value:
            return True
        return False

    def play(self, card: Card):
        if not self.can_play(card):
            raise Exception("Can't play card")
        self.pile.append(card)

        # Stacking if possible
        self.stack_total += card.stack_value
        if self.stack_total > 0:
            self.stacking = True

        pass

    def discard(self, card: Card):
        self.pile.append(card)

    def stop_stacking(self):
        self.stacking = False
        self.stack_total = 0

    def __len__(self) -> int:
        return len(self.pile)

    def __getitem__(self, item):
        return self.pile[item]