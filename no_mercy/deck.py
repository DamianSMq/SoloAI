import random
from collections import deque

from no_mercy.cards.card import Card, Color, Value

def standard_deck(deck):
    deck.clear()

    for color in Color:
        for i in range(2):
            for value in range(10):
                deck.append(Card(color, Value(value)))
            deck.append(Card(color, Value.SKIPALL))
            deck.append(Card(color, Value.DRAW4))

        for i in range(3):
            deck.append(Card(color, Value.REVERSE))
            deck.append(Card(color, Value.SKIP))
            deck.append(Card(color, Value.DISCARDALL))
            deck.append(Card(color, Value.DRAW2))

        # Wild cards
        for i in range(2):
            deck.append(Card(color, Value.REVERSEDRAW4, True))
            deck.append(Card(color, Value.COLORROULETTE, True))
        deck.append(Card(color, Value.DRAW6, True))
        deck.append(Card(color, Value.DRAW10, True))

def expanded_deck(deck):
    deck.clear()

    for color in Color:
        for i in range(2):
            for value in range(11):
                deck.append(Card(color, Value(value)))
            deck.append(Card(color, Value.SKIPALL))
            deck.append(Card(color, Value.DRAW4))

        for i in range(3):
            deck.append(Card(color, Value.REVERSE))
            deck.append(Card(color, Value.SKIP))
            deck.append(Card(color, Value.DISCARDALL))
            deck.append(Card(color, Value.DRAW2))

        # Wild cards
        for i in range(2):
            deck.append(Card(color, Value.REVERSEDRAW4, True))
            deck.append(Card(color, Value.COLORROULETTE, True))
            deck.append(Card(color, Value.DISCARDALL, True))
        deck.append(Card(color, Value.DRAW6, True))
        deck.append(Card(color, Value.REVERSEDRAW8, True))
        deck.append(Card(color, Value.DRAW10, True))

    for i in range(2):
        deck.append(Card(color, Value.FINALATTACK, True))
        deck.append(Card(color, Value.SUDDENDEATH, True))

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




