scripture = ""
book = ""
chapter = 0
most_chapt = 0
big_book = ""
big_script = ""

with open("books_and_chapters.txt") as f:
    for line in f:
        part = line.strip().split(":")
        scripture = part[0]
        book = part[2]
        chapter = int(part[1])

        if chapter > most_chapt:
            most_chapt = chapter
            big_book = book
            big_script = scripture

print(f"Scripture: {big_script}, Book: {big_book}, Chapters: {most_chapt}")
