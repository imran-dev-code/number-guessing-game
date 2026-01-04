import random
ask=input("enter your number between 1 to 100: ")
while True:
    guess=random.randint(1,100)
    if guess<int(ask):
        print("your number is highr than",guess)
    elif guess>int(ask):
        print("your unmber is lower than ",guess)
    else:
        print("you guessed correctly",guess)
    play_again=input("Do you want to play again? (yes/ no): ")
    if play_again.lower() == 'yes':
        ask=input("enter your number between 1 to 100: ")
    elif play_again.lower() == 'no':
        print("|||thank you for playing the game|||")
        break
