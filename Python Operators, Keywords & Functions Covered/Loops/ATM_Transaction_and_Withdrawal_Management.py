account_balance = 50000
how_many_transactions = int(input("Enter the how many Transactions :"))
Total_Deposition = 0
Total_withdrawals = 0
Success_Transaction = 0
Failed_Transaction = 0
for i in range(1 , how_many_transactions + 1):
    transaction_type = input("Enter the transaction type (Deposit/Withdrawal) :")

    if transaction_type =="Withdrawal":
        Withdrawal_Amount = float(input("Enter the Withdrawal Amount :"))   
        print(f"Withdrawal Amount = {Withdrawal_Amount}")
        if Withdrawal_Amount >=100 and Withdrawal_Amount <= 20000 and Withdrawal_Amount % 100 ==0 and Withdrawal_Amount <= account_balance:
            account_balance = account_balance - Withdrawal_Amount
            print(f"Withdrawal successfull")
            print(f"Balance : {account_balance}")
            Total_withdrawals = Total_withdrawals + Withdrawal_Amount
            Success_Transaction +=1
        else:
            print(f"Withdrawal Unsuccessful") 
            Failed_Transaction +=1    
    elif transaction_type == "Deposit":
        Deposit_Amount = float(input("Enter the Deposit Amount :"))
        if Deposit_Amount > 0 and Deposit_Amount <= 50000:
            account_balance = Deposit_Amount + account_balance
            print(f"Account Balance : {account_balance}")
            Total_Deposition = Total_Deposition + Deposit_Amount
            Success_Transaction +=1
        else:
            print(f"Enter amount above 0 and below 50000")
            Failed_Transaction +=1
    else:
        print(f"Enter the Transaction type ..")

print(f"Total deposit :{Total_Deposition}")
print(f"Total Withdrawal :{Total_withdrawals}")
print(f"Total Successful Transaction :{Success_Transaction}")
print(f"Total Failed Transaction :{Failed_Transaction}")
    
