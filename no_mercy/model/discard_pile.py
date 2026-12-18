from collections import deque

from no_mercy.model.cards.card import Card


class DiscardPile:
    def __init__(self):
        self.pile = deque()
    
    @property
    def top_card(self) -> Card:
        return self[-1]

    def play(self, card: Card):
        self.pile.append(card)

    def discard(self, card: Card):
        self.pile.appendleft(card)
        
    def discard_multiple(self, cards: list[Card]):
        self.pile.extendleft(cards)

    def __len__(self) -> int:
        return len(self.pile)

    def __getitem__(self, item):
        return self.pile[item]