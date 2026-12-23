from no_mercy.console_view import ConsoleView
from no_mercy.model.cards import Card
from no_mercy.model.game import Game, has_player_won, is_player_knockout
from no_mercy.model.deck import standard_deck, CardDeck
from no_mercy.model.players import BotPlayer
from no_mercy.observations import CardObservation


class GameController:
    def __init__(self, num_players:int, deck_constructor=standard_deck):
        players = [
            BotPlayer(f'Bot_{i}') for i in range(num_players)
        ]
        deck = CardDeck(deck_constructor)
        
        self.game = Game(players, deck)
        self.view = ConsoleView()
    
    def play(self, view=False):
        self.game.start()
        
        if view:
            self.view.start_game()
        
        i = 0
        while True:
            i += 1
            s = self.play_turn(view)
            
            if s:
                break
        
        if view:
            self.view.game_over()
        
        self.game.calculate_game_points()
    
    
    def play_turn(self, view=False) -> bool:
        if self.game.game_over:
            return True
        
        player = self.game.active_player
        
        # Skip turns
        if self.game.skips > 0:
            self.game.skips -= 1
        
        # Color roulette
        elif self.game.color_roulette:
            color = player.choose_roulette_color(self.game.get_player_observation(player))
            cards = self.game.draw_until_color(color)
            player.add_n_to_hand(cards)
            self.game.color_roulette = False
        
        # Final attack
        elif self.game.final_attack:
            self.game.resolve_final_attack(player)
        
        # Play normally
        else:
            draw = False
            while True:
                game_obs = self.game.get_player_observation(player)
                action = player.strategy(game_obs)
                if isinstance(action, CardObservation):
                    card = next((card for card in player.hand if card.id == action.id), None)
                    if self.game.can_play(card):
                        self.game.play(card, player)
                        break
                elif action is None:
                    draw = True
                    break
            
            # Choosing to draw
            if draw:
                if self.game.stacking:
                    cards = self.game.draw_stack()
                    player.add_n_to_hand(cards)
                else:
                    self.game.draw_until_playable(player)
        
        # Winning and loosing conditions
        if has_player_won(player):
            self.game.game_over = True
            return True
        elif is_player_knockout(player):
            self.game.knockout_current_player()
        
        if self.game.n_active_players == 1:
            self.game.game_over = True
            return True
        
        # Next turn
        self.game.next_turn()
        return False
    
