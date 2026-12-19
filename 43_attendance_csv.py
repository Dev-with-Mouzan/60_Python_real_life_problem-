# Problem 43: Attendance CSV
# Save a list of (name, status) attendance records into attendance.csv, then read the file back and print how many students were present and absent.
# Input [('Ali','P'),('Sara','A')]
# Output Present: 1, Absent: 1

list_student=[('ali','p'),('sara','a'),('omar','a')]
prent=0
abset=0
for i in list_student:
    if i[1]=='p':
        prent+=1
    else:
        abset+=1
print("present student: ",prent)
print("absent student: ",abset)