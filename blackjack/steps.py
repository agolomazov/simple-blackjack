from blackjack.deck import Deck
from blackjack.hand import Hand
from blackjack.chips import Chips

def take_bet(chips: Chips) -> None:
    
    while True:
        try:
            chips.bet = int(input('Сколько фишек вы хотите поставить? '))
            
        except:
            print('Извините, пожалуйста введите число')
        else:
            
            if chips.bet > chips.total:
                print('Извините, недостаточно фишек. Доступное количество фишек {}'.format(chips.total))
            else:
                break
            
def hit(deck: Deck, hand: Hand) -> None:
    single_card = deck.deal()
    hand.add_card(single_card)
    hand.adjust_for_ace()
    
def hit_or_stand(deck: Deck, hand: Hand) -> bool | None:    
    while True:
        x = input('Хотите ли взять ещё одну карту (hit) или остаться при текущих картах (stand). Введите h или s: ')
        
        if x[0].lower() == 'h':
            hit(deck=deck, hand=hand)
            return True
        elif x[0].lower() == 's':
            print('Игрок остается при текущих картах. Ход дилера.')
            return False
        else:
            print('Извините, ответ не понятен. Пожалуйста введите h или s: ')
            continue
    
def player_busts(player: Hand, dealer: Hand, chips: Chips) -> None:
    print('Превышение суммы 21 для Игрока')
    chips.loose_bet()

def player_wins(player: Hand, dealer: Hand, chips: Chips) -> None:
    print('Игрок выиграл')
    chips.win_bet()

def dealer_busts(player: Hand, dealer: Hand, chips: Chips) -> None:
    print('Игрок выиграл! Дилер превысил сумму в 21')
    chips.win_bet()
    
def dealer_wins(player: Hand, dealer: Hand, chips: Chips) -> None:
    print('Дилер выиграл!')
    chips.loose_bet()

def push(chips: Chips) -> None:
    print('Ничья!')
    chips.push_bet()
    
def show_some(player: Hand, dealer: Hand) -> None:
    print("\nКарты Дилера:")
    print("<карта скрыта>")
    print('', dealer.cards[1])
    print('\nКарты Игрока', *player.cards, sep='\n ')
    print("Карты игрока = ", player.value)
    
def show_all(player: Hand, dealer: Hand) -> None:
    print("\nКарты Дилера:", *dealer.cards, sep='\n ')
    print("Карты Дилера = ", dealer.value)
    print('\nКарты Игрока', *player.cards, sep='\n ')
    print("Карты игрока = ", player.value)