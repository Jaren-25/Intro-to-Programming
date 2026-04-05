
child_price = float(input("What is the price of a child's meal? "))
small_fry = float(input("What is the price of a small fry? "))
adult_price = float(input("What is the price of an adult's meal? "))
large_fry = float(input("What is the price of a large fry? "))
number_children = int(input("How many children are there? "))
number_adults = int((input("How many adults are there? ")))
sales_tax_rate = float(input("What is the sales tax rate? "))

subtotal = ((child_price + small_fry) * number_children) + ((adult_price + large_fry) * number_adults)
sales_tax = (sales_tax_rate * subtotal) / 100
total = subtotal + sales_tax
print()

print(f"Subtotal: ${subtotal:.2f}")
print(f"Sales Tax: ${sales_tax:.2f}")
print(f"Total: ${total:.2f}")
print()

pay_amnt = float(input("What is the payment amount? "))
print(f"Change ${pay_amnt - total:.2f}")
print()



