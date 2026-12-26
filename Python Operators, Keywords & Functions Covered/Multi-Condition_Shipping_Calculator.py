Order_Amount = int(input("Enter the Order Amount :"))
Premium_Member = input("Enter the Premium Member:")
International = input("Enter the International:")

if International == "True":
    print(f"shipping costs ₹500.")
elif Order_Amount < 3000:
    if Premium_Member == "True":
        if Order_Amount > 1500 :
            print(f"Shipping Charge: 0")
        else:
            print(f"shipping costs ₹100.")
    else :
        print(f"Paid shipping  .")
         
else:
    print(f"Shipping Charge: 0")

