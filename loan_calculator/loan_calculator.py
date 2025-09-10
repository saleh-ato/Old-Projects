loan_amount=None
num_of_loans=None
annual_interest_rate=None
monthly_interest_rate=None

loan_amount=int(input("How much is Loan?\n>"))
print(loan_amount)
annual_interest_rate=int(input("How much is annual interest rate of loan?\n>"))
monthly_interest_rate=float(annual_interest_rate/12)
print(monthly_interest_rate)
num_of_loans=int(input("How many loans per month are there?"))

payable_loan_per_month=loan_amount*(monthly_interest_rate/(1-((1+monthly_interest_rate)**(-num_of_loans))))
total_amount=num_of_loans*payable_loan_per_month
total_interest=total_amount-loan_amount
total_interest=num_of_loans*payable_loan_per_month - loan_amount

print("")
