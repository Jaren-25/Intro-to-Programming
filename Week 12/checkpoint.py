peoples = [
    "Stephanie 36",
    "John 29",
    "Emily 24",
    "Gretchen 54",
    "Noah 12",
    "Penelope 32",
    "Michael 2",
    "Jacob 10"
]

youngest_age = 99999999999
youngest_person = ""

for people in peoples:
    people = people.split()
    #print(people)
    name = people[0]
    age = people[1]

    age = int(age)

    if age < youngest_age:
        youngest_age = age
        youngest_person = name

print(f"The yongest person is {youngest_person} at {youngest_age} years old")