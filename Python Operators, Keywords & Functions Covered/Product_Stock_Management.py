Available_Stock = int(input("Enter the Available Stock :"))
Requested_Quantity = int(input("Enter the Requested Quantity :"))

if Requested_Quantity > Available_Stock:
    print(f"nsufficient stock")
elif Requested_Quantity == 0 or Requested_Quantity < 0 :
    print(f"invalid quantity")
else:
    print(f"Order Confirmed")
    Remaining_Stock = (Available_Stock - Requested_Quantity)
    print(f"Remaining Stock : {Remaining_Stock}")