no_of_customers = int(input("Enter the Number of Customers:"))

for i in range(1,no_of_customers+1):
    customer_name = input("Enter the Customer name :")
    age = int(input("Enter the Age :"))
    annual_income = float(input("Enter the Annual income :"))
    existing_insurance_status = input("Enter the (yes or no):")
    driving_experience = int(input("Enter the years of experience:"))
    print(f"Customer name : {customer_name}")
    print(f"Age : {age}")
    print(f"Annual income :{annual_income}")
    print(f"Existing insurance status :{existing_insurance_status}")
    print(f"Driving Experience :{driving_experience}")

    final_premium = 0

    if annual_income >= 200000:
        if driving_experience >= 2:
            if (age >= 18 and age <= 25):
                final_premium = final_premium + 15000
            elif (age >= 26 and age <= 40):
                final_premium = final_premium + 10000
            elif (age >= 41 and age <= 50):
                final_premium = final_premium + 12000
            elif (age >= 51 and age <= 60):
                final_premium = final_premium + 18000
            else :
                print(f"Enter age above 18 and below 60 ")
        else :
            print(f"Driving Experience should be above 2 year")
    else:
        print(f"Annual must be above 200000")

    if existing_insurance_status == "yes":
        insurance_discount = (final_premium * 10) / 100
        print(f"Insurance = {insurance_discount}")
        final_premium = final_premium - insurance_discount 
    else :
        print(f"No insurance")

    if driving_experience > 10: 
        experience_discount = (final_premium * 5)/100
        print(f"Discount on 10 years of Experience = {experience_discount}")
        final_premium = final_premium - experience_discount
    else:
        print(f"experience is below 10")

    if annual_income > 1000000:
        surcharge = (final_premium * 5) / 100 
        print(f"Surcharge = {surcharge}")
        final_premium = final_premium + surcharge
    else:
        print(f"No Surcharge")

    if final_premium > 0:
        print(f"final_premium = {final_premium}")



