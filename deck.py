from card import cards
import random


class decks:
    def __init__(self):
        self.deck = []

    def build_deck(self):
        self.deck = []
        for i in range(4):
            for j in range(13):
                if i == 0:
                    suit = "Hearts"
                    self.deck.append(cards(j, suit))
                elif i == 1:
                    suit = "Clubs"
                    self.deck.append(cards(j, suit))
                elif i == 2:
                    suit = "Spades"
                    self.deck.append(cards(j, suit))
                else:
                    suit = "Diamonds"
                    self.deck.append(cards(j, suit))

    def shuffle_deck(self):
        random.shuffle(self.deck)

    def deal_deck(self):
        size = int(len(self.deck) / 2)
        deck_1 = self.deck[:size]
        deck_2 = self.deck[size:]
        self.deck = []
        return deck_1, deck_2

    def __repr__(self):
        return f"{self.deck}"
