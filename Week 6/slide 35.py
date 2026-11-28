import csv

def read_csv(file_path):
    with open(file_path, "r", newline="") as file:
        csv_reader = csv.reader(file)
        headings = next(csv_reader)
        print("Headings:")
        print(headings)
        print("Values:")
        for values in csv_reader:
            print(values)

def run_task1():
    read_csv("clothing.csv")

run_task1()
