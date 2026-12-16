# Problem 35: Cinema Seat Booking
# A cinema has a 5x5 seat grid. Show the grid (O = free, X = booked). Let the user book a seat by row and column. Block double booking. Run until exit.
# Input Row Col inputs
# Output Grid updates after booking

try:
    while True:
        row=int(input("ENter the Row No :"))
        col = int (input("Enter the colum No: "))
        if row <=0 or col <= 0 or row > 5 or col > 5:
            print("Not valid input")
        for i in range (1,6):
            print(" ")
            for j in range(1,6):
                if i== row and j == col:
                    print("X",end=" ")
                else :
                    print("O",end= " ")
        choice= input("\nDO you want to book another seat: ").lower()
        if choice == 'n':
            break
except:
    print("error")