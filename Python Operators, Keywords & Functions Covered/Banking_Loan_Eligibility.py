Age =int(input("Enter the Age:"))
Monthly_Salary = int(input("Enter the Monthly Salary :"))
Credit_Score = int(input("Enter the Credit Score :"))
Existing_Emi = int(input("Enter the Existing Emi:"))
monthly_EMI = ((Monthly_Salary * 40)/100)
if Age >= 21 and Age <= 60 and Monthly_Salary >= 25000 and Credit_Score >=700 and Existing_Emi <= monthly_EMI :
    print(f"Loan Eligibility: Approved")
else:
    print(f"Loan Eligibility: Not Approved")