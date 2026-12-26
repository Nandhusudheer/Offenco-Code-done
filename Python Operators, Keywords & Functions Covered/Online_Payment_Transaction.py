Wallet_Balance = input("Enter the Wallet Balance: ")
Transaction_Amount = input("Enter the Transaction Amount: ")

Wallet_Balance = float(Wallet_Balance)
Transaction_Amount = float(Transaction_Amount)

if Transaction_Amount > 0 and Wallet_Balance >=Transaction_Amount :
    print(f"Transaction Successful")
    Remaining_Balance = (Wallet_Balance - Transaction_Amount)
    print(f"Remaining Balance: {Remaining_Balance}")
else:
    print(f"Transaction UnSuccessful")
