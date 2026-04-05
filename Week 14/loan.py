amt_borrowed = float(input("Amount borrowed: "))
interest_rate = float(input("Interest Rate: "))
num_payments = int(input("Number of payments: "))

numerator = amt_borrowed *interest_rate

denominator = 1 - ((1 + interest_rate) ** -num_payments)

payment_amt = numerator / denominator

print(f"Payment Amount: {payment_amt:.2f}")