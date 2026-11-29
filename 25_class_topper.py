# Problem 25: Class Topper
# Student records are given as a list of dictionaries with name and marks. Print the topper, class average and names of students who failed (marks below 40).
# Input [{'name':'Ali','marks':85}, {'name':'Sara','marks':35}]
# Output Topper: Ali, Average: 60.0, Failed: Sara

try:
    marks_list=[]
    no_of_student=int(input("Enter the number of subjects: "))
    if no_of_student <= 0:
        print("Number of students must be greater than zero.")
    else:
        for i in range(0,no_of_student):
            name=input("Enter the name of student: ")
            marks=int(input("Enter the marks of student: "))
            if marks < 0 or marks > 100:
                print("Marks should be between 0 and 100.")
                continue
            marks_list.append({"name":name, "marks":marks})

        print(marks_list)
        print("Topper is: ",max(marks_list, key=lambda x: x["marks"])["name"])
        print("Average marks is: ",sum(student["marks"] for student in marks_list)/no_of_student)
        print("fail students are: ",[str(student["name"]) for student in marks_list if student["marks"] < 40])

except ValueError:
    print("Invalid input. Please enter a valid number.")