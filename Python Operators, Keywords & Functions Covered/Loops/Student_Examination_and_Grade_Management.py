Number_of_Students = int(input("enter the Number of Students:"))
print(f"No of Students : {Number_of_Students}")
for i in range (1, Number_of_Students+1):
    M_marks = int(input("Enter the Mark of Maths :"))
    B_Marks = int(input("enter the Mark of Biology :"))
    C_Marks = int(input("Enter the Mark of Chemistry :"))
    P_Marks = int(input("Enter the Mark of Physics :"))
    S_Marks = int(input("Enter the Mark of Social :"))

    Total = (M_marks + B_Marks + C_Marks + P_Marks + S_Marks)
    Percentage = (Total/500)*100
    print(f"Total : {Total}")
    print(f"Percentage : {Percentage}")
    if (M_marks > 100 or B_Marks > 100 or  C_Marks > 100 or  P_Marks > 100 or S_Marks > 100 or M_marks < 0 or B_Marks < 0 or  C_Marks < 0 or  P_Marks  < 0 or S_Marks < 0 ) :
        print(f"Enter the Marks below 100 and above 0 ")
    elif (M_marks >= 40 and B_Marks >= 40 and C_Marks >=40 and P_Marks >= 40 and S_Marks >= 40) and (Percentage >= 50):
        print(f"Result : Pass")
        if Percentage >=90 and Percentage <= 100 :
            print(f"Grade : A+")
        elif Percentage >=80 :
            print(f"Grade : A")
        elif Percentage >=70:
            print(f"Grade : B")
        elif Percentage >=60 :
            print(f"Grade : C")
        elif Percentage >=50:
            print(f"Grade : D")
    else:
        print(f"Result : fail")
        print(f"Grade : F")

    