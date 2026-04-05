"""

"""

"""counter = 1
while counter < 10:
    counter = counter + 1
    print(counter)

print("Done!")"""


temp_c = 20

temp_unit ="a"

while temp_unit != "f" and temp_unit != "c":
    temp_unit = input("Display the temperature in C or F (c/f)? ").lower()


if temp_unit.lower() == "c":
    print(f"Current temperature is {temp_c} degrees celsius")
    #temp_unit = "c"
elif temp_unit.lower() == "f":
    temp_f = (temp_c * 5 / 9) + 32
    print(f"Current temperature is {temp_f:.0f} degrees fahrenheit")
    #temp_unit = "f"
else:
    print("Invalid input.  Expected f or c")

