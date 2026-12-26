Customer_name = input("Enter the Customer name :")
Age = int(input("Enter the Age :"))
Product_name = input("Enter the Product name :")
Product_price = float(input("Enter the Product price:"))
Required_quantity = int(input("enter the Required Quantity :"))
product_stock = 10
is_member = True

if Age >= 18:
    print(f" proceed")
    if Required_quantity > 0 and (Required_quantity <= product_stock ) :
        Total_Amount = (Product_price * Required_quantity)
        print(f"Total Amount : {Total_Amount}")
    elif Required_quantity <=0 or (Required_quantity > product_stock ) :
        print(f"Invalid quantity. Please enter an quantity below or equal to {product_stock}")

        # problem is that call above above does not craete new ok 
        Required_quantity = int(input("enter the Required Quantity :")) 
        Total_Amount = (Product_price * Required_quantity)
    if Total_Amount >= 10000 :
        Discount = ((Total_Amount * 20)/100)
        print(f"Discount :{Discount}")
        percentage = ((Discount/Total_Amount) * 100 )
        print(f"Discount percentage : {percentage}")
        Total_Amount = (Total_Amount -Discount)
    elif Total_Amount >= 5000:
        Discount = ((Total_Amount * 10)/100)
        print(f"Discount :{Discount}")
        percentage = ((Discount/Total_Amount) * 100 )
        print(f"Discount percentage : {percentage}")
        Total_Amount = (Total_Amount -Discount)
    elif Total_Amount >= 2000:
        Discount = ((Total_Amount * 5)/100)
        print(f"Discount :{Discount}")
        percentage = ((Discount/Total_Amount) * 100 )
        print(f"Discount percentage : {percentage}")
        Total_Amount = (Total_Amount -Discount)
    elif Total_Amount < 2000:
        print(f"No discount Available")
        

    if is_member:
        Total_Amount_Mem = ((Total_Amount * 5)/100)
        Total = (Total_Amount - Total_Amount_Mem)
        print(f"Member ship discount  :{Total_Amount_Mem}")
        print(f"Total Amount :{Total}")
    else :
        Total = Total_Amount
        print(f"Total Amount :{Total}")
                    
    if  Total > 10000:
        Grand_Total = (Total)
        print(f" free delivery")
        print(f"Grand Total : {Grand_Total}")
    elif Total <= 10000:
        Grand_Total = (Total + 50)
        print(f"Delivery Charage : 50")
        print(f"Grand Total : {Grand_Total}")
else:
    print(f"Customer must be at least 18 years old")
