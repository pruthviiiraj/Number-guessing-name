#computer should pick a random number from 1-100
#user should be able to input a guess
#the program should be able to compare guess to the number
#it should tell the user if the guess is too high, too low or correct
#user should keep guessing till they get the number right

import random

target = random.randint(1,100)
attempt = 0

print("CHOOSE THE DIFFICULTY")
print("EASY YOU GET 10 ATTEMPTS AND HARD YOU GET 5 ATTEMPTS")
mode = input("easy or hard: ")
if mode == "easy":
    max_attempts = 10
    print(f"you get {max_attempts} attempts")
elif mode == "hard":
    max_attempts = 5
    print(f"you get {max_attempts} attempts")
else:
    print("invaild difficulty, defaulting to hard.")
    max_attempts = 5

while True:
    try:
        guess = int(input("enter your guess: "))
    except ValueError:
        print("input can only be an integer")
        continue

    attempt += 1

    if guess < target:
        print("your guess is too low")
    elif guess > target:
        print("your guess is too high")
    else:
        print(f"nailed it! you got it right after {attempt} tries")
        break

    if attempt >= max_attempts:
        print(f"the number was {target}, better luck next time")
        break
    
    attempts_left = max_attempts - attempt
    print(f"you have {attempts_left} attempts left")

