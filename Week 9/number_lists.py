num_sibs = [1, 2, 0, 3, 7, 8, 10]


total_sibs = 0
for num in num_sibs:
    total_sibs += num

print("The total number of siblings is {total_sibs}")
avg_num = total_sibs / len(num_sibs)
print(f"The average number of siblings is {avg_num}")