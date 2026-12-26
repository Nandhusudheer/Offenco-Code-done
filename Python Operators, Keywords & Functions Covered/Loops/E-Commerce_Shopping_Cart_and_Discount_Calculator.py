number_of_products = int(input("Enter the Number of Products :"))
membership = input("Enter the membership :")
cart_value = 0

for i in range(1 , number_of_products + 1):
    product_name = input("Enter the Product name :")
    Price = float(input("enter the Price of Product :"))
    quantity = int(input("Enter the Quantity :"))
    print(f"Product Name : {product_name}")
    print(f"Price of Product : {Price}")
    print(f"Quantity of Product : {quantity}")

    Total = (Price * quantity)
    print(f" Product total based on the quantity  : {Total}")

    cart_value = cart_value + Total

if number_of_products <= 0:
    print(f"Enter above 0")
else:
    if cart_value >=10000:
        Discount = (cart_value * 20) / 100
        print(f"Discount : {Discount}")
        sub_Discount = (cart_value - Discount)
    elif cart_value >=5000:
        Discount = (cart_value * 15) / 100
        print(f"Discount : {Discount}")
        sub_Discount = (cart_value - Discount)
    elif cart_value >=2000:
        Discount = (cart_value * 10) / 100
        print(f"Discount : {Discount}")
        sub_Discount = (cart_value - Discount)
    else :
        sub_Discount = (cart_value)
     

    if membership == "True":
        Mem_discount = ((sub_Discount * 5) / 100)
        print(f"Membership discount : Applied")
        Grant_Total = (sub_Discount - Mem_discount)
        print(f"Grant Total : {Grant_Total}")
    else:
        print(f"Membership discount : Not Applied")
        Grant_Total = (sub_Discount)
        print(f"Grant Total : {Grant_Total}")

    



    

    