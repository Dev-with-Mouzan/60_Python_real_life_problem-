# Problem 28: BMI Checker
# A gym app calculates BMI = weight(kg) / height(m)^2. Categories: below 18.5 Underweight, up to 24.9 Normal, up to 29.9 Overweight, else Obese.
# Input 70 1.75
# Output BMI: 22.86, Normal

try:
    weight, height = map(float, input().split())
    bmi = weight / (height ** 2)
    if bmi < 18.5:
        category = "Underweight"
    elif bmi <= 24.9:
        category = "Normal"
    elif bmi <= 29.9:
        category = "Overweight"
    else:
        category = "Obese"
    print(f"BMI: {round(bmi, 2)}")
    print(category)
except:
    print("error")