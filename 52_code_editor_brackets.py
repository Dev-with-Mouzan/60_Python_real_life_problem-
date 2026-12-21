# Problem 52: Code Editor Brackets
# A code editor checks if brackets (), [] and {} in a line are properly balanced. Print Balanced or Not Balanced.
# Input {[()]}
# Output Balanced
# Input {[(])}
# Output Not Balanced

try:
    bk=input("Enter the bracker")
    if '{' in bk and '}' in bk :
        print("ok")
    if '[' in bk and ']' in bk:
        print ("valid")
    if '(' in bk and ')' in bk:
        print("ok g")
    else:
        print("imblance")

except Exception as e:
    print(e)