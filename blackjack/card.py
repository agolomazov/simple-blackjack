class Card():
    def __init__(self, suit: str, rank: str) -> None:
        self.suit = suit
        self.rank = rank
        
    def __str__(self) -> str:
        return self.rank + ' ' + self.suit