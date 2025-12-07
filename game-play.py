from blackjack.deck import Deck
from blackjack.hand import Hand
from blackjack.chips import Chips
from blackjack.steps import take_bet, show_some, hit_or_stand, player_busts, hit, show_all, dealer_busts, dealer_wins, player_wins, push

def game_play() -> None:
    # Приветственное сообщение
    print('Добро пожаловать в игру Блэкджек')
    playing = True
    
    # Установка фишек игрока
    player_chips = Chips()
    
    while True:
        # Приветственное сообщение
        print('Начнём игру')
        
        # Создайте и перемешайте колоду карт, выдайте каждому игроку по две карты
        deck = Deck()
        deck.shuffle()
        
        player_hand = Hand()
        player_hand.add_card(deck.deal())
        player_hand.add_card(deck.deal())
        
        dealer_hand = Hand()
        dealer_hand.add_card(deck.deal())
        dealer_hand.add_card(deck.deal())
        
        # Спросите у Игрока его ставку
        take_bet(player_chips)
        
        # Покажите карты (но оставьте одну из карт Дилера скрытой)
        show_some(player=player_hand, dealer=dealer_hand)
        
        while playing:
            # Спросите Игрока, хочет ли он взять дополнительную карту или остаться при текущих картах
            playing = hit_or_stand(deck, player_hand)
            
            # Покажите карты (но оставьте одну из карт Дилера скрытой)
            show_some(player_hand, dealer_hand)
            
            # Если карты игрока превысили 21, запустите player_busts() и выйдите из цикла
            if player_hand.value > 21:
                player_busts(player_hand, dealer_hand, player_chips)
                
        # Если карты Игрока не превысили 21, перейдите к картам Дилера и берите доп. карты до суммы карт >= 17
        if player_hand.value <= 21:
            
            while dealer_hand.value < 17:
                hit(deck, dealer_hand)
                
            # Показываем все карты
            show_all(player_hand, dealer_hand)
            
            # Выполняем различные варианты игры
            if dealer_hand.value > 21:
                dealer_busts(player_hand, dealer_hand, player_chips)
            elif dealer_hand.value > player_hand.value :
                dealer_wins(player_hand, dealer_hand, player_chips)
            elif dealer_hand.value < player_hand.value:
                player_wins(player_hand, dealer_hand, player_chips)
            else:
                push(player_chips)
        print('\nКоличество ваших фишек: {}'.format(player_chips.total))
        
        if player_chips.total:
            new_game = input('Хотите сыграть снова? Y/n ')
        
            if new_game[0].lower() == 'y':
                playing = True
                continue
            else:
                playing = False
                print('Спасибо за игру!')
                break
        else:
            print('У вас не осталось фишек! ВЫ БАНКРОТ!')
            break
        
game_play()