Basic_Salary = int(input("ente the Basic Salary :"))

if Basic_Salary > 50000 :
    Bonus = (Basic_Salary * 20 / 100)
    print(f"Basic Salary : {Basic_Salary}")
    print(f"Bonus : {Bonus}")
    Total_Salary = (Basic_Salary + Bonus)
    print(f"Total Salary : {Total_Salary}")
elif 30000 <= Basic_Salary :
    Bonus = (Basic_Salary * 10 / 100)
    print(f"Basic Salary : {Basic_Salary}")
    print(f"Bonus : {Bonus}")
    Total_Salary = (Basic_Salary + Bonus)
    print(f"Total Salary : {Total_Salary}")
else :
    Bonus = (Basic_Salary * 5 / 100)
    print(f"Basic Salary : {Basic_Salary}")
    print(f"Bonus : {Bonus}")
    Total_Salary = (Basic_Salary + Bonus)
    print(f"Total Salary : {Total_Salary}")
