Purchase_Amount = int(input("enter the Purchase amount :"))
Premium_Member = input("enter the Premium memeber :")
Coupon_Available = input("enter the Coupon Available :")
Premium_Member = (Premium_Member == "True")
Coupon_Available = (Coupon_Available == "True")
if Purchase_Amount > 2000 and Premium_Member or Coupon_Available  :
    print(f"Discount Eligible: True")
else:
    print(f"Discount Eligible: False")