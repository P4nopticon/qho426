def export(file_path, count):
    print("Exporting...")
    with open(file_path, "a", newline="") as file:
        for _ in range(count):
            item_id = input("Please enter the item id: ")
            item_name = input("Please enter the item name: ")
            item_colour = input("Please enter the item colour: ")
            file.write(f"{item_id},{item_name},{item_colour}\n")
    print("Done!")

def run():
    export("exported_items.csv", 2)
values = ["1", "Shirt", "Mercury"]
item_name = values[1]
print(item_name)


run()
