books = []

book_name = ""
while book_name.lower() != "stop":
    book_name = input("Type in the name of a book: ")
    if book_name != "stop":
        books.append(book_name)


#books.pop(2)
#books.remove("The book of Job")

books.clear()

if len(books) > 0:
    print("Here is the list of books:")
    for book in books:
        print(" * " + book)
else:
    print("You have no books")



