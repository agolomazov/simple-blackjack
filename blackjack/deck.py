from blackjack.cards import suits, ranks
from blackjack.card import Card
import random

class Deck():
    def __init__(self) -> None:
        self.deck: list[Card] = []
        for suit in suits:
            for rank in ranks:
                self.deck.append(Card(suit, rank))
            
    def __str__(self) -> str:
        deck_comp = ''
        for card in self.deck:
            deck_comp += '\n' + card.__str__()
        return 'В колоде находятся карты: ' + deck_comp
    
    def shuffle(self):
        random.shuffle(self.deck)
        
    def deal(self) -> Card:
        single_card = self.deck.pop()
        return single_card