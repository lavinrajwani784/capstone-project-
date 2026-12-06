import random
attempts_list = []

def show_score():
    if len(attempts_list) <=0:
        print("There is currently no high score, it's yours for the taking!")
    else:
        print(f"The current high score is {min(attempts_list)} attempts")

def start_game():
    random_number = int(random.randint(1,10))
    print("hi there welcome to the game of gusses")
    player_name = input("enter your name: ")
    wanna_play = input(f"hi {player_name} would you like to play the gussing game? ")
    attempts = 0
    show_score()
    while wanna_play.lower()=="yes":
        try:
            guess = int(input("pick a numer between 1 and 10: "))
            if guess < 1 or guess > 10:
                raise ValueError("please guess a number with in the given range")
            if guess == random_number:
                print("congrats you guessed it right")
                attempts += 1
                attempts_list.append(attempts)
                print(f"it took you {attempts} attempts")
                play_again = input("would you like to play again? ")
                attempts = 0
                show_score()
                random_number = int(random.randint(1,10))
                if play_again.lower()=="no":
                    print("THAT'S COOL HAVE A NICE DAY")
            elif guess < random_number:
                print("it's lower")
                attempts += 1
            elif guess > random_number:
                print("it's higher")
                attempts += 1
        except ValueError as er:
            print(f"({er})")
    else:
        print("THAT'S COOL HAVE A NICE DAY")

if __name__=="__main__":
    start_game()