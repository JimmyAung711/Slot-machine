import random
def spin():
          options = ['🍒','🍇','🍉','🍋','🍊']
          #options = ['a','b','c','d','e']
          return [random.choice(options) for _ in range(3)]
def show(row):
          print(' | '.join(row))
def cashOut(row, bet):
          if row[0] == row[1] == row[2]:
                    match row[0]:
                              case '🍒': return 5 * bet
                              case '🍇': return 6 * bet
                              case '🍉': return 7 * bet
                              case '🍋': return 8 * bet
                              case '🍊': return 10 * bet
                    
          else:
                    return 0
          
def main():
          balance = 100
          print('******************')
          print('   Slot machine   ')
          print('******************')
          if balance <= 0:
                    print('Your balance is not enough.')
          while balance > 0:
                    print(f'Your balance is {balance}.')
                    bet= input('Enter your bet amount: ')
                    if not bet.isdigit():
                              print('Please enter a number of bet amount.')
                    else:
                              bet = int(bet)
                              if bet > balance:
                                        print('You do not have that amount.')
                              else:
                                        balance -= bet
                                        row = spin()
                                        show(row)
                                        payout = cashOut(row,bet)
                                        if payout > 0:
                                                  print(f'You won ${payout}')
                                        else:
                                                  print('Sorry you lost this round.')
                                        balance += payout
                                        playAgain = input('Do you want to play again? (Y/N): ').upper()
                                        if playAgain != 'Y':
                                                  break
                              print('------------------------------------------')
                              print(f'Game over!Your balance is {balance}.')
                                        
if __name__ == "__main__":
          main()