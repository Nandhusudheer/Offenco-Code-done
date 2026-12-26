Multiple_customers = int(input("Enter the Number of Customers :"))

for i in range(1 , Multiple_customers+1):
    Customer_name = input("Enter the Customer name :")
    Units = int(input("Enter the Number of Units Consumed:"))
    Category = input("Enter the Category (domestic/commercial) :")
    print(f"Customer Name : {Customer_name}")
    print(f"Units : {Units}")
    print(f"Category : {Category}")

    if Units <=0 :
        print(f"Enter proper units")
    else:
        if Category =="domestic":
            if Units <=100:
                Domestic_rate = (Units * 2)
                print(f"Domestic Rate : {Domestic_rate}")
            elif Units <= 200 and Units > 100 :
                Domestic_rate = ((Units - 100) * 3) + (100 * 2)
                print(f"Domestic Rate : {Domestic_rate}")
            elif Units > 200 and Units <= 300:
                Domestic_rate = ((Units-200) * 5) + (100 * 2) + (100 * 3)
                print(f"Domestic Rate : {Domestic_rate}")
            else:
                Domestic_rate = ((Units-300) * 7) + (100 * 2) + (100 * 3) + (100 * 5)
                print(f"Domestic Rate : {Domestic_rate}")

                if Units > 500:
                    Add_charge = (Domestic_rate * 5)/100
                    total_Charge = (Domestic_rate + Add_charge) 
                    print(f"Total charge : {total_Charge}")
                else:
                    total_Charge = (Domestic_rate) 
                    print(f"Total charge : {total_Charge}")    

        elif Category =="commercial":
            if Units <=100:
                Commercial_rate = (Units * 5)
                print(f"Commercial rate : {Commercial_rate}")
            elif Units <= 200 and Units > 100 :
                Commercial_rate = ((Units-100) * 7) + (100 * 5)
                print(f"Commercial rate : {Commercial_rate}")
            elif Units > 200 and Units <= 300:
                Commercial_rate = ((Units-200) * 10) + (100 * 5) + (100 * 7)
                print(f"Commercial rate : {Commercial_rate}")
            else:
                Commercial_rate = ((Units-300) * 12) + (100 * 5) + (100 * 7) + (100 * 10)
                print(f"Commercial rate : {Commercial_rate}")

                if Units > 500:
                    Add_charge = (Commercial_rate * 5)/100
                    total_Charge = (Commercial_rate + Add_charge) 
                    print(f"Total charge : {total_Charge}")
                else:
                    total_Charge = (Commercial_rate) 
                    print(f"Total charge : {total_Charge}")


    


    
             

        






