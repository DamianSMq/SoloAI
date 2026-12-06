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
    def __init__(self):
        self.deck = deque()


