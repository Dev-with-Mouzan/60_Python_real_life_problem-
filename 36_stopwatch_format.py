# Problem 36: Stopwatch Format
# A race timer gives total seconds. Convert it to HH:MM:SS format with leading zeros.
# Input 3725
# Output 01:02:05

try:
    t=int(input("ENter the time in seconds: "))
    if t < 0 :
        print("Input cannot be negative")
    else :
        hours = t // 3600
        minutes = (t % 3600) // 60
        seconds = t % 60
        if hours in range(0,10):
            print(f"0{hours}:",end="")
        else:
            print(f"{hours}:",end="")
        if minutes in range(0,10):
            print(f"0{minutes}:",end="")
        else:
            print(f"{minutes}:",end="")
        if seconds in range(0,10):
            print(f"0{seconds}")
        else:
            print(f"{seconds}")
        

except :
    print("error")

