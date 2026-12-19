# Problem 42: File Marks Reader
# A file marks.txt has one line per student in the form name,marks. Read it and print the average, highest and lowest marks with student names.
# Input Ali,80 Sara,90 Omar,70
# Output Avg: 80.0, High: Sara 90, Low: Omar 70

students = []
with open('marks.txt', 'r') as f:
    for line in f:
        name, marks = line.strip().split(',')
        students.append((name, int(marks)))

marks = [m for _, m in students]
average = sum(marks) / len(marks)
highest = max(students, key=lambda x: x[1])
lowest = min(students, key=lambda x: x[1])

print(f"Avg: {average}")
print(f"High: {highest[0]} {highest[1]}")
print(f"Low: {lowest[0]} {lowest[1]}")