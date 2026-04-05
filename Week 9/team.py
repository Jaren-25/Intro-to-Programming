print("Enter a list of numbers, type 0 when finished.")

numbers = []
user = 1
sum = 0
avg = 0
max = 0

while user != 0:
    user = int(input("Enter number: "))
    if user != 0:
        numbers.append(user)

for number in numbers:
    #print(number)
    sum += number
    avg = sum/len(numbers)
    if number > max:
        max = number

print(f"your total is {sum}")
print(f"The avergae is {avg}")
print(f"The max value is {max}")