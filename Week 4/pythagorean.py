import math

a = int(input("a= "))
b = int(input("b= "))

new_a = math.pow(a, 2)
new_b = math.pow(b, 2)

print(new_a)
print(new_b)
#math.sqrt

print(f"{math.sqrt(new_a + new_b):.2f}")

