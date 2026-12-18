# Problem 41: Employee Bonus (OOP)
# Create a base class Employee (name, salary) and child classes Manager (bonus 20%) and Developer (bonus 10%). Print each employee's total pay using one common method name.
# Input Ali Manager 100000
# Output Total pay: 120000.0

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def total_pay(self):
        return self.salary

class Manager(Employee):
    def total_pay(self):
        return self.salary * 1.20

class Developer(Employee):
    def total_pay(self):
        return self.salary * 1.10

employees = []
while True:
    data = input()
    if data == 'done':
        break
    name, role, salary = data.split()
    salary = int(salary)
    if role == 'Manager':
        employees.append(Manager(name, salary))
    elif role == 'Developer':
        employees.append(Developer(name, salary))

for emp in employees:
    print(f"Total pay: {emp.total_pay()}")