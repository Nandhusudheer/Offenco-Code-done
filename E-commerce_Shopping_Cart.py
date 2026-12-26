product_price = int(input("enter the Product Price :"))
quantity = int(input("enter the Quantity :"))
Total_Amount = (product_price * quantity)

if 5000 <= Total_Amount :
    Discount = (Total_Amount*10/100)
    Final_Amount = (Total_Amount - Discount)
    print(f"Total Amount : {Total_Amount}")
    print(f"Discount : {Discount}")
    print(f"Final Amount : {Final_Amount}")
else :
    print(f"Total Amount : {Total_Amount}")