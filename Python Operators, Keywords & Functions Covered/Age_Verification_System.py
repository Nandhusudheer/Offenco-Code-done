birth_year = input("Enter the Birth Year :")
Current_Year = input("Enter the Current Year :")
birth_year = int(birth_year)
Current_Year = int(Current_Year)
Age = (Current_Year - birth_year)

if Age < 13 :
    print(f"Age : {Age}")
    print(f"Access Level: Restricted")
elif Age >=13 and Age <=17 :
    print(f"Age : {Age}")
    print(f"Access Level: Limited Access.")
elif Age >=18 :
    print(f"Age : {Age}")
    print(f"Access Level: Full Access")
