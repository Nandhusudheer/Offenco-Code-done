Units = int(input("Enter the Units :"))

if Units <= 100:
    First_100 = (Units * 2)
    print(f"Below_100 :{First_100}")
    print(f"Total Bill: {First_100}")
elif Units <=200:
    Next_100_Units = ((Units - 100) * 3)
    print(f"First 100 Units: 200")
    print(f"Next 100 Units:{Next_100_Units}")
    Total_Bill = (Next_100_Units + 200)
    print(f"Total bill :{Total_Bill}")
elif 200 < Units:
    Above200 = (Units -200)
    Above_200 = ((Units - 200) * 5)
    print(f"First 100 Units: 200")
    print(f"Next 100 Units: 300")
    print(f"Remaining {Above200} Units: {Above_200}")
    Total_Bill = (Above_200 + 200 + 300)
    print(f"Total Bill: {Total_Bill}")


