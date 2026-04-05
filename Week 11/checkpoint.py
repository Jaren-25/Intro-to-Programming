with open("books.txt") as titles:

    for line in titles:
        print(line.strip())