class Player:
    def __init__(self, hand, name):
        self.hand = hand
        self.name = name

    def __repr__(self):
        return f"{self.name} has the following hand {self.hand}"
