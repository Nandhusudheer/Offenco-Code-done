Starting_number = int(input("Enter the Starting number :"))
Ending_number = int(input("Enter the Ending number :"))


if (Starting_number > Ending_number):
    print(f"Enter a valid number")
else:
    count = 0
    for i in range (Starting_number , Ending_number+1):
        temp = i
        length = 0
        
        while temp >0:
            length += 1
            temp = temp // 10
        temp = i
        sum = 0
        while temp > 0:
            digit = temp % 10
            sum += digit ** length
            temp =temp // 10

        if sum == i:
            print(f"Armstrong Number {i} .")
            count+=1

    if count == 0:
        print(f"No Armstrong number found")
    else:
        print(f"Total Count : {count}")

