import random
import matplotlib.pyplot as plt

# Draw a line using the two lists supplied by the caller.
def display_line(x, y):
    plt.xlabel("x values")
    plt.ylabel("y values")
    plt.plot(x, y)
    print("Line plot ready.")
    plt.show()

# Prepare the data and call the plotting function.
def run_task1():
    x_values = [1, 2, 3, 4, 5]
    y_values = [1, 4, 9, 16, 25]
    display_line(x_values, y_values)

# Draw the inner square: red, dotted, circle markers.
def small():
    x = [3, 4, 4, 3, 3]
    y = [3, 3, 4, 4, 3]
    plt.plot(x, y, "ro:")
    print("Small square added.")

# Draw the middle square: green, dashed, square markers.
def medium():
    x = [2, 5, 5, 2, 2]
    y = [2, 2, 5, 5, 2]
    plt.plot(x, y, "gs--")
    print("Medium square added.")

# Draw the outer square: blue, solid, pentagon markers.
def large():
    x = [1, 6, 6, 1, 1]
    y = [1, 1, 6, 6, 1]
    plt.plot(x, y, "bp-")
    print("Large square added.")

# Read a numeric coordinate and return an (x, y) tuple.
def coordinate():
    x = float(input("Enter an x value: "))
    y = float(input("Enter a y value: "))
    return (x, y)

# Collect four points into two lists.
def path():
    print("Retrieving path...")
    x_values = []
    y_values = []
    for _ in range(4):
        data = coordinate()
        x_values.append(data[0])
        y_values.append(data[1])
    return [x_values, y_values]

# Plot the collected points in input order.
def run_task3():
    values = path()
    plt.xlabel("x values")
    plt.ylabel("y values")
    plt.plot(values[0], values[1], "ro--")
    print("Path ready.")
    plt.show()

# Collect one line's style settings in a dictionary.
def data():
    paths = {}
    paths["line"] = input("Line style (:, --, -): ")
    paths["colour"] = input("Colour (r, g, b): ")
    paths["marker"] = input("Marker (o, s, ^): ")
    return paths

# Generate the requested number of random lines.
def generate():
    print("How many lines would you like to display?")
    number = int(input())
    for _ in range(number):
        values = data()
        x = random.sample(range(1, 11), 5)
        y = random.sample(range(1, 11), 5)
        plt.plot(x, y, color=values["colour"],
                 linestyle=values["line"],
                 marker=values["marker"])
        print("Line added.")
    plt.show()

# Start and finish the program.
def run():
    print("Running....")
    generate()
    print("Done!")

def run_task2():
    small()
    medium()
    large()
    plt.axis("equal")
    plt.show()

if __name__ == "__main__":
    print("1: Line | 2: Squares | 3: Path | 4: Dictionary")
    choice = input("Choose an activity: ")
    if choice == "1":
        run_task1()
    elif choice == "2":
        run_task2()
    elif choice == "3":
        run_task3()
    elif choice == "4":
        run()
    else:
        print("Choose a number from 1 to 4.")