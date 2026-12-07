import random
from collections import deque

from no_mercy.card import Card, Color, Value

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


deck = CardDeck()
deck.shuffle()

discard_pile = DiscardPile()

hand = deck.draw_n(7)
print(len(deck))

for card in hand:
    print(card)
    discard_pile.play(card)

print(len(discard_pile))

print(deck[0])
deck.restock(discard_pile.pile)
print(len(deck))
print(len(discard_pile))
print(deck[0])




