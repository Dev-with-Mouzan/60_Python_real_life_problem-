# Problem 38: Duplicate Roll Numbers
# During registration roll numbers were entered in a list. Print the roll numbers that appear more than once and how many times.
# Input [101, 102, 101, 103, 102, 101]
# Output 101: 3 times, 102: 2 times

from collections import Counter
rol_list=[101,102,103,101,101,11,101,102,102]
list_counter= Counter(rol_list)

for i in list_counter:
    if list_counter[i]>1:
        print(i,list_counter[i])