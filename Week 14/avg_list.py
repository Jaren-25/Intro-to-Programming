
numbers = []

user = -1
avg = 0
total = 0

while user != 0:
    user = int(input("Enter number: "))

    if user != 0:
        numbers.append(user)

for i in numbers:
    number = i
    total += number

avg = total / len(numbers)

print(f"The average is: {avg:.3f}")