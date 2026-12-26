username = input("enter the username :")
password = input("enter the password :")

if username == "admin" and password == "admin123" :
    print(f"Login Successful")
    print(f"Welcome Admin!")
else:
    print(f"Login Unsuccessful")