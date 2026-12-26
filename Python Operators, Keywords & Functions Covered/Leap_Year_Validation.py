Year = int(input("Enter the Year  :"))
if Year % 400 == 0  :
    print(f"{Year} is a Leap year")
elif (Year % 100 == 0 and (not Year % 400 == 0)):
    print(f"{Year} is a not a Leap year")
elif (Year % 4 == 0 and (not Year % 100 == 0)):
    print(f"{Year} is a Leap year")
else :
    print(f"{Year} is a not a Leap year")