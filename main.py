from deck import decks
from Player import Player
from Game import game_logic

my_deck = decks()
my_deck.build_deck()
my_deck.shuffle_deck()
my_deck_1, my_deck_2 = my_deck.deal_deck()
player_1 = Player(my_deck_1, "Abhay")
player_2 = Player(my_deck_2, "Tsering")
print(f"{player_1}\n")
print(f"{player_2}\n")
game = game_logic(player_1, player_2)
play_game = True
while play_game is True:
    win, play_game = game.play_round()
    print(win)
