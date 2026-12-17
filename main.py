import random

from no_mercy import Game
from no_mercy.deck import CardDeck
from no_mercy.players import BotPlayer

#random.seed(1)

players = [
    BotPlayer(f'Bot_{i}') for i in range(6)
]

deck = CardDeck()

print(len(deck))

game = Game(players=players, deck=deck)

game.start_game()
print(len(game.deck))
print(len(game.discard_pile))
print("start")

while not game.play_turn():
    n = 0
    for player in players:
        n += player.n_cards
    n_cards = len(game.deck) + len(game.discard_pile) + n
    print(n_cards)
    pass

print(f'Game over')

player = game.active_player

game.calculate_game_points()

print(player.points)
