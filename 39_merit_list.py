# Problem 39: Merit List
# Students are given as (name, marks). Sort by marks in descending order, break ties by name, and print rank, name, marks. Equal marks get the same rank.
# Input [('Ali',90),('Sara',90),('Omar',80)]
# Output 1 Ali 90, 1 Sara 90, 3 Omar 80

students = [('Ali', 90), ('Sara', 90), ('Omar', 80)]
sorted_students = sorted(students, key=lambda x: (-x[1], x[0]))

rank = 1
for i, (name, marks) in enumerate(sorted_students):

    if i > 0 and marks < sorted_students[i - 1][1]:
        rank = i + 1
    print(f"{rank} {name} {marks}")
