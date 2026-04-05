with open("hr_system.txt") as data:
    for i in data:
        i = i.strip().split(" ")
        print(f"Name: {i[0].strip()} (ID: {int(i[1])}), Title: {i[2].strip()}, ${float(i[3]):.2f}")
        #print(float(i[3]))