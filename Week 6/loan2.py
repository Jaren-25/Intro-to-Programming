
loan_size = int(input("On a scale of 1-10 how large is the loan? "))
credit_history = int(input("On a scale of 1-10 how good is your credit history? "))
income = int(input("On a scaleo f 1-10 how high is your income? "))
down_payment = int(input("On a scale of 1-10 how large is your down payment? "))

accepted = False

if loan_size >= 5:
    if credit_history >= 7 and income >= 7:
        accepted = True
    elif (credit_history >= 7 or income >= 7) and down_payment >= 5:
        accepted = True
    else:
        accepted = False
else:
    if credit_history < 4:
        accepted = False
    else:
        if income >= 7 or down_payment >= 7:
            accepted = True
        elif income >= 4 and down_payment >= 4:
            accepted = True
        else:
            accepted = False


if accepted == True:
    print("Yes")
else:
    print("No")

