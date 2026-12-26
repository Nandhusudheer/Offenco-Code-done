Parking_Duration = int(input("Enter the Parking Duration :"))
Parking_after_30 = (Parking_Duration - 30)

if Parking_Duration <=30 :
    print(f"First 30 Minutes: Free")
elif Parking_Duration <=120 :
    print(f"First 30 Minutes: Free")
    print(f"Billable Duration: {Parking_after_30}")
    Parking_fee_20 = (Parking_after_30 // 60)
    Parking_fee_20_float = (Parking_after_30 % 60)
    if Parking_fee_20_float > 0:
        Parking_fee_20 +=1
    Charge_20 =(Parking_fee_20  *20)
    print(f"Parking fee : {Charge_20}")
 
else :
    print(f"First 30 Minutes: Free")
    print(f"Billable Duration: {Parking_after_30}")
    Parking_after_120 = Parking_Duration - 120 
    Parking_after_30 = Parking_after_120 // 60
    Parking_after_30_float = Parking_after_120 % 60

    if Parking_after_30_float > 0:
        Parking_after_30 +=1
    Total =20 + (Parking_after_30 * 30)
    print(f"Parking fee : {Total}")


    
    



    






        


         
        


    

        


    

























        
    



    



    

    



    

    