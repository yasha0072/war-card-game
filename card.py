class cards:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def __repr__(self):
        rank_names = {
            9: "JACK",
            10: "QUEEN",
            11: "KING",
            12: "ACE",
        }
        if self.rank in rank_names:
            return f"{rank_names[self.rank]} of {self.suit}"
        else:
            return f"{self.rank + 2} of {self.suit}"
