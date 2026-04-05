# f = open("Week 11\\myfile.txt")
# for line in f:
#     print(line.strip())
# f.close()

fruits = []


#Supperior method
with open("Week 11\\notes.txt") as f:
    for line in f:
        fruits.append(line.strip())

print("Friuts:")
for fruit in fruits:
    print(fruit)

fruit_text = "apple,banana,stawberry"
print(fruit_text)
fruitsplit = fruit_text.split(",")
print(fruitsplit)

#next(f) skips header of .csv file
