# Problem 50: ATM Notes Dispenser
# An ATM has notes of 5000, 1000, 500 and 100. For a given amount, print the minimum number of notes of each type.
# Input 8600
# Output 5000 x 1, 1000 x 3, 500 x 1, 100 x 1

amount = 8600

notes_5000 = amount // 5000
remaining = amount % 5000
notes_1000 = remaining // 1000
remaining = remaining % 1000
notes_500 = remaining // 500
remaining = remaining % 500
notes_100 = remaining // 100

if notes_5000 > 0:
    print(f"5000 x {notes_5000}")
if notes_1000 > 0:
    print(f"1000 x {notes_1000}")
if notes_500 > 0:
    print(f"500 x {notes_500}")
if notes_100 > 0:
    print(f"100 x {notes_100}")