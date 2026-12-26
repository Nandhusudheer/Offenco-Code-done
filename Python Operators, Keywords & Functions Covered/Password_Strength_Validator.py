Password = input("Enter the Password :")
if Password == "password123":
    print(f"Password Status: Not Valid")
elif len(Password) >= 8 and Password != Password.lower() and ("0" in Password or "1" in Password or "2" in Password or "3" in Password or "4" in Password or "5" in Password or "6" in Password or "7" in Password or "8" in Password or "9" in Password):
    print(f"Password Status: Valid")
else : 
    print(f"Password Status: Not Valid")