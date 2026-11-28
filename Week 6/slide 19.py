def search(file_path):
    print("Searching...")
    with open(file_path, "r") as file:
        for line in file:
            print(f"Looked in {line.strip()}.")
    print("...Done!")

def run_task3():
    search("library.txt")

run_task3()
