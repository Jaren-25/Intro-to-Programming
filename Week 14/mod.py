import math

#x = (48271x) mod (2^31 - 1)

result = 0
i = 0

x = int(input("Value for x: "))
y = int(input("Value for y: "))

while i < y:

    equation = ((48271 * x) * y * ((2 ** 31) - 1)) / x
    result += equation
    i +=1

print(result)