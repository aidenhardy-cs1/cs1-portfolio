#LoanPayment.py


"""This program takes information from the user about
their loan and gives information back about their interest
payment, principal payment, and remaining balance."""


    #loan_payment function
def loan_payment(principal, rate, time):
    monthly_payment = ( principal * ( rate / 12 ) ) / (1 - ( 1 + ( rate / 12 ) ) ** (-12 * time ) )
    
    return monthly_payment


    #initialize variables
loan_amount = float(input("Enter the loan amount: "))

interest_rate = float(input("Enter annual rate as a decimal: "))

loan_length = int(input("Enter the number of years of the loan: "))

loan_length_months = loan_length * 12

month = 1

remaining_balance = loan_amount

    #calculate other variables
monthly_payment = loan_payment(loan_amount, interest_rate, loan_length)

total_payment = monthly_payment * (loan_length * 12)



    #main program
print(f"\nThe monthly payment will be ${monthly_payment:.2f}")

print(f"The total payments over {loan_length} years will be ${total_payment:.2f}")

print(f"The total interest paid over {loan_length} years will be ${total_payment - loan_amount:.2f}\n\n")


    #loan amorization table
print("Loan Amorization Table:\n")

print("Month\tInterest payment\tPrincipal Payment\tRemaining Balance")


while month <= loan_length_months:    
    interest_payment = interest_rate * remaining_balance / 12
    
    principal_payment = monthly_payment - interest_payment
    
    remaining_balance -= principal_payment
    
    
    print(f"{month}\t\t{interest_payment:.2f}\t\t\t\t{principal_payment:.2f}\t\t\t\t{remaining_balance:.2f}")
    
    month += 1







































