# Problem 47: Shop Sales Report
# Quarterly sales of 3 shops are given as a 3x4 matrix. Print total per shop, total per quarter and the best shop.
# Input [[10,20,30,40],[15,25,35,45],[5,5,5,5]]
# Output Shop totals: 100, 120, 20, Best: Shop 2

q_list=[[10,20,40],[15,3,45],[5,5,5,5]]
total_list=[]
for i in q_list:
    total_list.append(sum(i))
for i in total_list:
    print(i,end= ",")

print("yy",(total_list.index(max(total_list)))+1)
          