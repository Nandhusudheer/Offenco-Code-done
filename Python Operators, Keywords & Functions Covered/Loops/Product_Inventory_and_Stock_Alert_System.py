how_many_products = int(input("Enter the total stock:"))
Total_summary = 0
for i in range(1 , how_many_products+1):
    product_name = input("Enter the Product name:")
    available_stock = int(input("enter the Availble stock quantity :"))
    minimum_stock_level = int(input("Enter the minimum stock level :"))
    product_price = float(input("Enter the Product price :"))

    print(f"Product Name : {product_name}")
    print(f"Available stock : {available_stock}")
    print(f"Product price : {product_price}")

    if product_price <= 0 or available_stock < 0  or minimum_stock_level < 0:
        print(f"Enter correct price")
    elif available_stock ==0 :
        print(f"Product out of stock")
    else:
        if available_stock >= minimum_stock_level:
            print(f"Sufficient")
        elif available_stock < minimum_stock_level :
            print(f"Availble products are not sufficient ")
            add_unit =  minimum_stock_level - available_stock 
            print(f"Units needed to add : {add_unit}")

    Total_summary = Total_summary + available_stock * product_price
print(f"Inventory : {Total_summary}")

        



