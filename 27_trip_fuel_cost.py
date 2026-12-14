# Problem 27: Trip Fuel Cost
# A car gives 15 km per litre and petrol costs Rs 280 per litre. Take trip distance in km and print fuel needed and total cost (for a round trip too).
# Input 300
# Output Fuel: 20.0 L, Cost: 5600.0, Round trip: 11200.0

try:
    d=int(input("Enter the distance in kilometers: "))
    if d<=0:
        print("Distance cannot be zero negative")
    else:
        fuel=d/15
        cost_fuel=fuel*280
        print("fuel",round(fuel,2))
        print("cost of fuel",round(cost_fuel,2))
        print("round trip cost",round(cost_fuel*2,2))
except Exception as e:
    print("An error occurred:", e)
