from blackjack.card import Card
from blackjack.cards import values

class Hand():
    def __init__(self) -> None:
        self.cards: list[Card] = []
        self.value: int = 0
        self.aces: int = 0
        
    def add_card(self, card: Card) -> None:
        self.cards.append(card)
        self.value += values[card.rank]
        
        # тузы
        if card.rank == 'Туз':
            self.aces += 1
    
    def adjust_for_ace(self):
        while self.value > 21 and self.aces:
            self.value -= 10
            self.aces -= 1