
accounts = []
balances = []
user_account = ""
user_balance = ""
total = 0
avg = 0

while user_account != "quit":
    user_account = input("What is the name of the account? ")
    if user_account != "quit":
        user_balance = float(input("What is the current balance of the account? "))

        accounts.append(user_account)
        balances.append(user_balance)


print()
print("Account Information")
for i, account in enumerate(accounts):
    balance = balances[i]
    print(f"{account.capitalize()} - ${balance:.2f}")

total = sum(balances)
avg = sum(balances)/len(balances)

print()

print(f"Total: ${total}")
print(f"Average: ${avg:.2f}")