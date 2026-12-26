Age = int(input("Enter the Age :"))
Payment_Verified = input("enter the payment verified :")
Account_Verified = input("enter the Account Verified :")
Payment_Verified = (Payment_Verified == "True")
Account_Verified = (Account_Verified == "True")
if Age >=18 and Payment_Verified and Account_Verified  :
    print(f"Ride Booking Status: Allowed")
elif Age <18 :
    print(f"Ride Booking Status: Not Allowed")
elif not Payment_Verified and not Account_Verified :
    print(f"Ride Booking Status: Not Allowed")
    print(f"Reason: Payment Verification Pending")
    print(f"Reason: Account Verification Pending")
elif not Payment_Verified :
    print(f"Ride Booking Status: Not Allowed")
    print(f"Reason: Payment Verification Pending")
elif not Account_Verified:
    print(f"Ride Booking Status: Not Allowed")
    print(f"Reason: Account Verification Pending")







    