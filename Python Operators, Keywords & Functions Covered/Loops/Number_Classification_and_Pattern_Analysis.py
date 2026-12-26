starting_number = int(input("Enter the Starting number:"))
ending_number = int(input("Enter the Ending Number :"))
Count_even = 0
Count_odd = 0
Count_3 = 0
Count_3_5 = 0
Count_Prime = 0


if starting_number < ending_number:
    for i in range(starting_number , ending_number):
        if i % 2 ==0:
            Count_even +=1
        else:
            Count_odd +=1
        if i % 3 == 0:
            Count_3 +=1
        if i % 3 ==0 and i % 5 ==0:
            Count_3_5 +=1


        divisor = 0
        for d in range (1 , i+1):
            if i % d ==0:
                divisor +=1
        if divisor == 2:
            Count_Prime +=1
        

    print(f"Total Even number :{Count_even}")
    print(f"Total Odd number :{Count_odd}")
    print(f"Divisible by 3 :{Count_3}")
    print(f"Divisible by 3 and 5 :{Count_3_5}")
    print(f"Total prime number :{Count_Prime}")
        
else:
    print(f"Enter starting number smaller than ending number ")