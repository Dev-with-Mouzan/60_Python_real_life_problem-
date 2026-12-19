# Problem 46: Courier Charges
# A courier charges by weight: up to 1 kg Rs 200, up to 5 kg Rs 500, above that Rs 100 per extra kg beyond 5. Other city adds Rs 150. Take weight and city type, print charge.
# Input 7 other
# Output Charge: Rs 850

try:
    fare=0
    w= int(input("Enter the weight of the corier: "))
    city_type=input("Enter the city Type : (in/out)").lower()
    if w <= 0:
        print("Please Enter a valid weight")
    else:
        if w == 1 and city_type == "in":
            fare = 200
        elif w == 1 and city_type == "out":
            fare = 350
        elif w > 1 and w <=5 and city_type =="in":
            fare = 500
        elif w >1 and w <= 5 and city_type == "out":
            fare = 750
        elif w>5 and city_type == "in":
            fare = 500 + ((w -5)*100)
        else:
            fare = 650 +((w-5)*100)
        print(fare)
except Exception as e:
    print(e)
    