with open("library.txt", "r") as file:
    for line in file:
        print(line.strip())


def search_books(path):
    print("Searching...")
    sections, books = "", "Books:\n"
    with open(path, "r") as file:
        for line in file:
            if line.startswith("Section"):
                sections += line
            else:
                books += line
    print("Done!")
    return sections + "\n" + books

def save(path, data):
    print("Saving...")
    with open(path, "w") as file:
        file.write(data)
    print("Done!")

def run_task4():
    data = search_books("books.txt")
    save("section-books.txt", data)

run_task4()
