def monthly_emi(principal, annual_rate=10.5, years=3):
    r = annual_rate / 12 / 100
    n = years * 12
    emi = principal*r*(1+r)**n/((1+r)**n-1)
    return emi

def loan_summary(principal, annual_rate=10.5, years=3, fee_percent=1):
    emi = monthly_emi(principal=principal, annual_rate=annual_rate, years=years)
    total_payable = emi * years * 12
    total_interest = total_payable - principal
    processing_fee = principal * fee_percent / 100

    return (
        round(emi, 2),
        round(total_payable, 2),
        round(total_interest, 2),
        round(processing_fee, 2)
    )

while True:
    print("\n1. Quick EMI")
    print("2. Full Summary")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        principal = float(input("Enter principal: "))
        annual_rate = float(input("Enter annual rate: "))
        years = int(input("Enter years: "))

        print("Monthly EMI:", round(monthly_emi(principal, annual_rate, years), 2))

    elif choice == "2":
        principal = float(input("Enter principal: "))
        annual_rate = float(input("Enter annual rate: "))
        years = int(input("Enter years: "))

        emi, total, interest, fee = loan_summary(principal, annual_rate, years)

        print("Monthly EMI:", emi)
        print("Total Payable:", total)
        print("Total Interest:", interest)
        print("Processing Fee:", fee)

    elif choice == "3":
        print("Exiting Program")
        break

    else:
        print("Invalid choice! Please try again.")