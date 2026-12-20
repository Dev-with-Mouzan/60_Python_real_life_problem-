
# Problem 48: Weather Log
# Temperatures for 7 days are given. Print the hottest and coldest day, average temperature and how many days were above average.
# Input [32, 35, 30, 38, 36, 29, 33]
# Output Hottest: Day 4, Coldest: Day 6, Avg: 33.29, Above avg: 3

w_list= [32, 35, 30, 38, 40, 29, 33]
abov = 0
print("Hotest day",w_list.index(max(w_list))+1)
print("coldest day",w_list.index(min(w_list))+1)
print("Avg",round(sum(w_list)/7,2))
for i in w_list:
    if i > int(sum(w_list)/7):
       abov +=1

print("above Days",abov)


