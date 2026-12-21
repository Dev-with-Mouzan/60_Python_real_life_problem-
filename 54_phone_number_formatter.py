# Problem 54: Phone Number Formatter
# A form accepts Pakistani mobile numbers starting with 03 and having 11 digits. If valid print in the format 03XX-XXXXXXX, otherwise print Invalid.
# Input 03001234567
# Output 0300-1234567

try:
    pho_no=input("Enter your phone No:")
    if len(pho_no) == 11:
        if pho_no[0] == '0' and pho_no[1] == '3':
            for i in range(0,len(pho_no)):
                if i == 4:
                    print(f"-{pho_no[i]}",end="")
                else:
                    print(pho_no[i],end="")
        else:
            print("Not a pakistani No")
    else :
        print("Invalid")
except Exception as e:
    print(e)

