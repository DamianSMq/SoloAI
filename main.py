from no_mercy import Game
from no_mercy.game.deck import CardDeck, expanded_deck
from no_mercy.players import BotPlayer

def print_state(game: Game):
    print('----')
    print(game.n_active_players)
    print(game.discard_pile.top_card)
    print(game.active_player.name)

#random.seed(1)

players = [
    BotPlayer(f'Bot_{i}') for i in range(3)
]

#deck = CardDeck(deck_type=standard_deck)
deck = CardDeck(deck_type=expanded_deck)

game = Game(players=players, deck=deck)

game.start_game()

print("start")

i = 0
while True:
    
    i += 1
    
    s = game.play_turn()
    
    print(f"--- Turn {i} ---")
    print("| ", end='')
    for player in game.players:
        print(f"{player.name:5} | ", end="")
    print("\n| ", end='')
    for player in game.players:
        if player in game.active_players:
            print(f"{player.n_cards:^5} | ", end="")
        else:
            print(f"{'-':^5} | ", end="")
    print()
    
    if s:
        break

print(f'Game over')

player = game.active_player

game.calculate_game_points()

print(player.name)
print(player.points)
