# Problem 34: Gym Membership
# A gym offers 1 month (Rs 3000), 3 months (5% off), 6 months (10% off) and 12 months (20% off). Take months and print the total fee and per month cost.
# Input 6
# Output Total: 16200.0, Per month: 2700.0

try:
    month=int(input("Enter the no of month: (1-12)"))
    if month <=0 or month >12:
        print("Our fees is for 12 month only")
    if month == 1:
        t_fee = 3000
    elif month == 3:
        t_fee = 3000 * 3
        t_fee = t_fee - (t_fee *0.05)   

    elif month == 6:
        t_fee = 3000 * 6
        t_fee = t_fee - (t_fee *0.1)
    elif month == 12 :
        t_fee = 3000 * 12
        t_fee = t_fee - (t_fee * 0.2)
    else :
        fee = 3000 

    print( "The total fee ", t_fee)
    print(" The fee per month is", t_fee / month )

except :
    print ("Error")