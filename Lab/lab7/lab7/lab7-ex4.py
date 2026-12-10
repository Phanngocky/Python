# lab 7 - exercise 4

from random import randint

def play():
    secret = randint(1,100)
    tries = 0
    print("I'm thinking of a number between 1 and 100, try to guess it!\n")
    while True:
        guess = int(input("your guess: "))
        tries = tries + 1
        if guess < secret:
            print("too low")
        elif guess > secret:
            print("too high")
        else:
            break
    print("Congratulations, you guessed it in", tries, "guess(es)\n")
    return tries

def summary(games,guesses,best):
    intformat = "{0:>20s}: {1}"
    print(intformat.format("Total games",games))
    print(intformat.format("Total guesses",guesses))
    print("{0:>20s}: {1:.1f}".format("Average guesses",guesses/games))
    print(intformat.format("Best game",best))

def stop_playing():
    answers = [ 'y', 'n' ]
    answer = 'x'
    while answer not in answers:
        answer = input("Do you want to play again (enter 'y' or 'n'): ").strip().lower()
    return answer == 'n'

#############################

print("Welcome to the Guessing Game\n")

total_games = 0
total_guesses = 0
best_game = 0

while True:
    guesses = play()
    total_guesses += guesses
    total_games += 1
    if best_game == 0 or guesses < best_game:
        best_game = guesses
    if stop_playing():
        break
    print()

print()
summary(total_games,total_guesses,best_game)

print("\nThank you for using the Guessing Game\n")




