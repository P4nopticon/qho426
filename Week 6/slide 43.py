import csv

def extract(file_path):
    print("Extracting...")
    names = ""
    with open(file_path, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader)
        for values in reader:
            names += values[1] + "\n"
    print("Done! The extracted items are as follows:")
    print(names, end="")

def run_task2():
    extract("clothing.csv")

run_task2()
