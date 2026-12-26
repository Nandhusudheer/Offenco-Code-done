Monthly_Salary = int(input("Enter the Monthly Salary :"))
Proposed_EMI = int(input("enter the Proposed EMI :"))

Orginal_EMI_Percentage = ((Proposed_EMI / Monthly_Salary)*100)

if Orginal_EMI_Percentage <= 40 and Monthly_Salary > 0 and Proposed_EMI > 0 :
    print(f"EMI Percentage : {Orginal_EMI_Percentage}")
    print(f"Loan Affordability: Affordable")
else:
    print(f"EMI Percentage : {Orginal_EMI_Percentage}")
    print(f"Loan Affordability: Not Affordable")

    
