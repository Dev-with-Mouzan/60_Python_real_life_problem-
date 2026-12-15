# Problem 32: Rock Paper Scissors
# Play against the computer for 5 rounds. Keep score and print the final winner. Reject invalid inputs without wasting the round.
# Input User choices
# Output Final Score and Winner

import random

user_score = 0
comp_score = 0

for i in range(5):
    user = input().lower()
    if user not in ['rock', 'paper', 'scissors']:
        print("Invalid input")
        continue
    computer = random.choice(['rock', 'paper', 'scissors'])
    if user == computer:
        continue
    elif (user == 'rock' and computer == 'scissors') or \
         (user == 'paper' and computer == 'rock') or \
         (user == 'scissors' and computer == 'paper'):
        user_score += 1
    else:
        comp_score += 1

print(f"User: {user_score}, Computer: {comp_score}")
if user_score > comp_score:
    print("You win")
elif comp_score > user_score:
    print("Computer wins")
else:
    print("Draw")