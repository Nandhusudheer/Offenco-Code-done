Food_Amount = int(input("enter the Food Amount : "))
Distance = int(input("enter the Distance :"))

if 5 < Distance  :
    B_Distance = (Distance - 5)
    C_Charge = (B_Distance * 10)
    print(f"Food Amount : {Food_Amount}")
    Delivery_Charge = (30 + C_Charge)
    print(f"Delivery Charge : {Delivery_Charge}")
    Final_Amount = (Food_Amount + Delivery_Charge)
    print(f"Final_Amount : {Final_Amount}")
else :
    print(f"Food Amount : {Food_Amount}")
    print(f"Delivery Charge : 30")
    Final_Amount = (Food_Amount + 30)
    print(f"Final_Amount : {Final_Amount}")