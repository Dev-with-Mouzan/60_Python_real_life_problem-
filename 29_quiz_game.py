# Problem 29: Quiz Game
# Create a 5 question quiz using a list of dictionaries (question, options, answer). Ask each question, count the score and print Pass if score is 3 or more.
# Input User answers
# Output Score: 4/5, Pass

questions = [
    {'question': 'What is 2+2?', 'options': ['3', '4', '5'], 'answer': '2'},
    {'question': 'Capital of Pakistan?', 'options': ['Karachi', 'Islamabad', 'Lahore'], 'answer': '2'},
    {'question': 'Largest planet?', 'options': ['Earth', 'Jupiter', 'Mars'], 'answer': '2'},
    {'question': 'Python is?', 'options': ['Language', 'Snake', 'Both'], 'answer': '3'},
    {'question': '100°C is?', 'options': ['Freezing', 'Boiling', 'Warm'], 'answer': '2'}
]

score = 0
for q in questions:
    print(q['question'])
    for i, opt in enumerate(q['options'], 1):
        print(f"{i}. {opt}")
    answer = input()
    if q['answer'] == answer:
        score += 1

print(f"Score: {score}/5")
print("Pass" if score >= 3 else "Fail")