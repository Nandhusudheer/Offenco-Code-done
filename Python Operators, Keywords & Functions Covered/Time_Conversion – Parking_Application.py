Parking_Time = int(input("Enter the Parking Time :"))

Parking_Front = (Parking_Time // 60)
Parking_Middle =(Parking_Time / 60)
Parking_Back1 = ( Parking_Middle - Parking_Front)
Parking_Back = int(Parking_Back1 * 60)
print(f"Parking Duration: {Parking_Front} Hours {Parking_Back}  Minutes")
Hour_Round = int(-(-Parking_Middle // 1))
print(f"Billable Hours: {Hour_Round}")

if Hour_Round > 0 :
    Parking_Fee = (Hour_Round * 20)
    print(f"Parking Fee : {Parking_Fee}")
else:
    print(f"Enter the Parking time! ")


