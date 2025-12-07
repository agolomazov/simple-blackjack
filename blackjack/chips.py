class Chips:
    
    def __init__(self, total: int = 100) -> None:
        self.total = total
        self.bet = 0
        
    def win_bet(self):
        self.total += self.bet
        self.bet = 0
    
    def loose_bet(self):
        self.total -= self.bet
        self.bet = 0
        
    def push_bet(self):
        self.bet = 0