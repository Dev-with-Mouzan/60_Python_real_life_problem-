# Problem 31: Number Guessing Game
# The computer picks a random number from 1 to 50. The player has 5 attempts. After each guess print Too high or Too low. Print the result at the end.
# Input Guesses typed by user
# Output You won in 3 attempts

import random

target = random.randint(1, 50)
attempts = 5

for i in range(attempts):
    guess = int(input())
    if guess < target:
        print("Too low")
    elif guess > target:
        print("Too high")
    else:
        print(f"You won in {i+1} attempts")
        break
else:
    print(f"Game over. Number was {target}")