# Problem 49: Attendance Defaulters
# Attendance is stored as a dictionary {name: 'PPAPPAPP...'} where P is present and A is absent. Print students below 75% with their percentage.
# Input {'Ali':'PPPPAAPA','Sara':'PPPPPPPA'}
# Output Ali: 62.5%

attendance = {'Ali':'PPPPAAPA','Sara':'PPPPPPPA'}

for name, records in attendance.items():
    present = records.count('P')
    total = len(records)
    percentage = (present / total) * 100
    if percentage < 75:
        print(f"{name}: {percentage:.1f}%")