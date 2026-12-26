Total_Classes = int(input("Enter the Total Classess :"))
Attended_Classes =int(input("Enter the attended Classes :"))
Attendance_percentage = ((Attended_Classes / Total_Classes) * 100)

if Attendance_percentage >= 75 :
    print(f"Attendace_percentage : {Attendance_percentage}")
    print(f"Status : Eligible")
else :
    print(f"Attendace_percentage : {Attendance_percentage}")
    print(f"Status : Not Eligible")