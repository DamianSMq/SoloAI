import random
from collections import deque

from no_mercy.cards.card import Card, Color
from no_mercy.cards import *

def standard_deck(deck):
    deck.clear()

    for color in Color:
        for i in range(2):
            for value in range(10):
                deck.append(NumberCard(color, value))
            deck.append(SkipAllCard(color))
            deck.append(Draw4Card(color))

        for i in range(3):
            deck.append(ReversedCard(color))
            deck.append(SkipCard(color))
            deck.append(DiscardAllCard(color))
            deck.append(Draw2Card(color))

        # Wild cards
        for i in range(2):
            deck.append(WildReverseDraw4Card())
            deck.append(WildColorRouletteCard())
        deck.append(WildDraw6Card())
        deck.append(WildDraw10Card())

def expanded_deck(deck):
    deck.clear()

    for color in Color:
        for i in range(2):
            for value in range(11):
                deck.append(NumberCard(color, value))
            deck.append(SkipAllCard(color))
            deck.append(Draw4Card(color))

        for i in range(3):
            deck.append(ReversedCard(color))
            deck.append(SkipCard(color))
            deck.append(DiscardAllCard(color))
            deck.append(Draw2Card(color))

        # Wild cards
        for i in range(2):
            deck.append(WildReverseDraw4Card())
            deck.append(WildColorRouletteCard())
            deck.append(WildDiscardAllCard())
        deck.append(WildDraw6Card())
        deck.append(WildReverseDraw8Card())
        deck.append(WildDraw10Card())

    for i in range(2):
        deck.append(WildFinalAttackCard())
        deck.append(WildSuddenDeathCard())

class CardDeck:
    def __init__(self, deck_type=expanded_deck):
        self.deck_type = deck_type
        self.deck = deque()

        self.deck_type(self.deck)

    def shuffle(self):
        random.shuffle(self.deck)

    def draw(self) -> Card:
        if len(self.deck) <= 0:
            raise IndexError("Can't draw from empty deck")
        return self.deck.popleft()

    def draw_n(self, n=2) -> list[Card] | None:
        if len(self.deck) < n:
            raise IndexError("Not enough cards in deck to draw")
        cards = []
        for i in range(n):
            cards.append(self.draw())
        return cards

    def restock(self, discard_pile: deque):
        aux = []

        for i in range(len(discard_pile) - 1):
            aux.append(discard_pile.popleft())

        random.shuffle(aux)
        self.deck.extend(aux)

    def full_restock(self, discard_pile: deque):
        self.deck.extend(discard_pile)
        discard_pile.clear()

    def __len__(self) -> int:
        return len(self.deck)

    def __getitem__(self, index):
        return self.deck[index]




