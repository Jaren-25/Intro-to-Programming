pizza_price = float(input("What is the price of pizza? "))
slice_number = int(input("How many slices per pizza? "))

slice_price = pizza_price / slice_number
print()

print(f"Price per slice ${slice_price:.2f}")
print("THAT'S ENOUGH SLICES!!!!")
