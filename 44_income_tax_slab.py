# Problem 44: Income Tax Slab
# Assume yearly tax slabs: up to Rs 500000 is 0%, next 500000 is 10%, above Rs 1000000 is 20% on the extra amount. Take yearly salary and print tax.
# Input 1200000
# Output Tax: 90000.0

try:
    salary=  int (input("Enter your salary: "))
    if salary < 0 :
        print("Salary cannot be negative")
    else:
        print("your salary is : ",salary)
        if salary <=500000:
            print("you don't have to pay tax")
        elif salary > 500000 and salary <= 1000000:
            tax = (salary-500000) * 0.1
            print("Tax amount is : ",tax)
        else :
            tax =500000*0.1 + (salary-1000000)* 0.2
            print("Tax amount is : ",tax)


except :
    print("error")
