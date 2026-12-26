for i in range (1,6):
    print(f"Employee : {i}")
    employee_name = input("Enter the employee name :")
    basic_salary = float(input("Enter the basic salary :"))
    years_of_experience = int(input("Enter the  years of experience :"))
    performance_rating = int(input("Enter the performance rating (1–5) :"))
    print(f"Employee name : {employee_name}")
    print(f"basic salary : {basic_salary}")
    if years_of_experience < 0 or (performance_rating > 5 or performance_rating < 1) :
        print(f"Enter the Valide Experience and Ratings")
    elif (performance_rating == 4 or performance_rating ==5):
        if years_of_experience >=10:
            Calculate_Bonus = ((basic_salary * 20) / 100 )
            final_amount = (basic_salary + Calculate_Bonus)
            print(f"bonus_amount : {Calculate_Bonus}")
            print(f"Final_Salary : {final_amount}") 
        elif years_of_experience >=5:
            Calculate_Bonus = ((basic_salary * 15) / 100 )
            final_amount = (basic_salary + Calculate_Bonus)
            print(f"bonus_amount : {Calculate_Bonus}")
            print(f"Final_Salary : {final_amount}")
        else:
            Calculate_Bonus = ((basic_salary * 10) / 100 )
            final_amount = (basic_salary + Calculate_Bonus)
            print(f"bonus_amount : {Calculate_Bonus}")
            print(f"Final_Salary : {final_amount}")    
    elif (performance_rating == 3 ):
        Calculate_Bonus = ((basic_salary * 5) / 100 )
        final_amount = (basic_salary + Calculate_Bonus)
        print(f"bonus_amount : {Calculate_Bonus}")
        print(f"Final_Salary : {final_amount}")
    elif (performance_rating < 3 ):
        final_amount = (basic_salary )
        print(f"bonus_amount : No bonus")
        print(f"Final_Salary : {final_amount}")    
        
