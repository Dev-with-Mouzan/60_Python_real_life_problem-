# Problem 45: Number Plate Validator
# A traffic system accepts plates in the format ABC-123 (3 capital letters, hyphen, 3 digits). Check a list of plates and print valid and invalid ones separately.
# Input ['LEA-123','ab-12','ISB-999']
# Output Valid: LEA-123, ISB-999, Invalid: ab-12

try:
    No_plate=input("Enter youe no plate No: ")
    uper = 0
    hifn = False
    gigit = 0
    if len(No_plate) < 7:
        print("Invalid No palte")
    else:
        for i in No_plate:
            if i.isupper():
                uper += 1
            elif i == "-":
                hifn =True
            elif i.isdigit():
                gigit += 1
            else:
                continue
        if uper == 3 and hifn == True and gigit == 3:
            print("valid No plate")
        else:
            print("Invalid")
except Exception as e:
    print("Error",e)
            
