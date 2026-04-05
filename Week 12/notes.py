total = 0
max = 0
spaced = []
with open("nums-vertical.txt") as vert:
    for line in vert:
        line = int(line)
        total += line
        print(line)

        if line > max:
            max = line
print(f"Total is: {total}")
print(f"The max is: {max}\n")



with open("nums-horizontal.txt") as horiz:
    for column in horiz:
       for part in column.split("|"):
            num = int(part.strip())
            total += num
            if num > max:
                max = num
