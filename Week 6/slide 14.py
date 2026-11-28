def run_task2():
    print("The first 5 characters are:")
    display_chars(path="library.txt", count=5)
    print("The first line is:")
    display_line("library.txt")
    print("The full text is:")
    display_text("library.txt")


def display_chars(path, count):
    with open(path, "r", encoding="utf-8") as file:
        print(file.read(count))


def display_line(path):
    with open(path, "r", encoding="utf-8") as file:
        print(file.readline().strip())


def display_text(path):
    with open(path, "r", encoding="utf-8") as file:
        print(file.read())


if __name__ == "__main__":
    run_task2()