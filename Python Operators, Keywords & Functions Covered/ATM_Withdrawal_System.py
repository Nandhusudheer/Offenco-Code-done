Account_Balance = int(input("Enter the Account balance :"))
Withdrawal_Amount = int(input("Enter the Withdrawal Amount :"))

if Withdrawal_Amount > 0 and Account_Balance >= Withdrawal_Amount and Withdrawal_Amount % 100 == 0 :
    print(f"Withdrawal Successfull")
    Remaining_Balance = (Account_Balance - Withdrawal_Amount)
    print(f"Remaining Balance : {Remaining_Balance}")
else :
    print(f"Withdrawal UnSuccessfull")
