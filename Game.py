class game_logic:
    def __init__(self, player_1, player_2):
        self.player_1 = player_1
        self.player_2 = player_2
        self.war = []

    def play_round(self):
        if not self.player_1.hand:
            return (
                f"{self.player_1.name} has no more cards left {self.player_2.name} wins",
                False,
            )

        if not self.player_2.hand:
            return (
                f"{self.player_2.name} has no more cards left {self.player_1.name} wins",
                False,
            )

        card_1 = self.player_1.hand[0]
        card_2 = self.player_2.hand[0]

        if card_1.rank > card_2.rank:
            self.player_2.hand.pop(0)
            self.player_1.hand.pop(0)
            self.player_1.hand.append(card_1)
            self.player_1.hand.append(card_2)
            print(f"{self.player_1}\n")
            print(f"{self.player_2}\n")
            return f"{self.player_1.name} wins", True

        elif card_1.rank < card_2.rank:
            self.player_1.hand.pop(0)
            self.player_2.hand.pop(0)
            self.player_2.hand.append(card_2)
            self.player_2.hand.append(card_1)
            print(f"{self.player_2}\n")
            print(f"{self.player_1}\n")
            return f"{self.player_2.name} wins", True

        else:
            return self.play_war()

    def play_war(self):
        if len(self.player_1.hand) < 3:
            return (
                f"{self.player_1.name} has no more cards left {self.player_2.name} wins",
                False,
            )

        if len(self.player_2.hand) < 3:
            return (
                f"{self.player_2.name} has no more cards left {self.player_1.name} wins",
                False,
            )

        self.war.extend(self.player_1.hand[:3])
        self.war.extend(self.player_2.hand[:3])

        del self.player_1.hand[:3]
        del self.player_2.hand[:3]
        if not self.player_1.hand:
            return (
                f"{self.player_1.name} has no more cards left {self.player_2.name} wins",
                False,
            )
        if not self.player_2.hand:
            return (
                f"{self.player_2.name} has no more cards left {self.player_1.name} wins",
                False,
            )

        if self.player_1.hand[0].rank > self.player_2.hand[0].rank:
            self.war.append(self.player_1.hand[0])
            self.war.append(self.player_2.hand[0])
            self.player_1.hand.pop(0)
            self.player_2.hand.pop(0)
            self.player_1.hand.extend(self.war)
            print(f"{self.player_1}\n")
            print(f"{self.player_2}\n")
            self.war = []
            return f"{self.player_1.name} wins the war", True
        elif self.player_2.hand[0].rank > self.player_1.hand[0].rank:
            self.war.append(self.player_2.hand[0])
            self.war.append(self.player_1.hand[0])
            self.player_1.hand.pop(0)
            self.player_2.hand.pop(0)
            self.player_2.hand.extend(self.war)
            print(f"{self.player_2}\n")
            print(f"{self.player_1}\n")
            self.war = []
            return f"{self.player_2.name} wins the war", True
        else:
            return self.play_war()
