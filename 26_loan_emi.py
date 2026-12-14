# Problem 26: Loan EMI
# A bank gives a loan with monthly interest. EMI = P*r*(1+r)^n / ((1+r)^n - 1), where r is monthly rate. Take principal, yearly rate (%) and months. Print EMI and total payable.
# Input 100000 12 12
# Output EMI: 8884.88, Total: 106618.56

try:
    principal, rate, months = map(int, input().split())
    r = (rate / 100) / 12
    emi = principal * r * (1 + r) ** months / ((1 + r) ** months - 1)
    total = emi * months
    print(f"EMI: {round(emi, 2)}")
    print(f"Total: {round(total, 2)}")
except:
    print("error")