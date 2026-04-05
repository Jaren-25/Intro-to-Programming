# TODO: Part 1 - make lists of the first and last names of people at your table
first_names = ["Eli", "Isaque", "Camden", "Tim","Jaren"]
last_names = ["Yorgesen", "Sandi","McArthur", "Warner","Reed"]

#list.insert(position, "item")
# Somebody new joins your table
# TODO: Part 2- add them to the list

first_names.append("Bob t.")
last_names.append("Builder")

first_names.insert(2, "Ethan")
last_names.insert(2, "Furgeson")

#list.remove("exact string")
#list.pop(index)
# Somebody from your table wins a trip to Hawaii and will be gone the rest of the semester
# TODO: Part 3 - remove them from your list

first_names.pop(5)
last_names.pop(5)

full_names = []

# TODO: Part 4 - Print the full names of the people at your table
# TODO: Turn it into a numbered list

print(first_names)
print(last_names)


# for i in range(len(first_names)):
    #first_name = first_names[i]
    #last_name = last_names[i]
    #print(f"{i + 1}. {first_name} {last_name}")
#these two ^ v do the same thing
for i, first_name in enumerate(first_names):
    last_name = last_names[i]
    print(f"{i + 1}. {first_name} {last_name}")
    full_names.append(f"{last_names[i]}, {first_names[i]}")


# TODO: Part 5 - Sort the full names
#permenantly sort
#list.sort()

#print words in sorted order
#for list in sorted(lists):
    #print(list)

print("\nSorted full names:")
full_names.sort()
for i, full_name in enumerate(full_names):
    print(full_name)
