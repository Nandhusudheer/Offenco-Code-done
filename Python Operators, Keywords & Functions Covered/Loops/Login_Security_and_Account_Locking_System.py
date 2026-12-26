for i in range ( 1 ,4):
    username = input("Enter the Username :")
    password = input("Enter the Password :")
    if username == "admin" :
        if password == "Admin@123":
            print(f"Login Successful")
            break
        else:
            print(f"Invalid Password")
    elif password == "Admin@123":
        print(f"Invalid Username")
    else:
        print(f"Invalid Credentials")
else:
    print(f"Account is Locked")

        

