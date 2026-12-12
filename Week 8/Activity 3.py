import matplotlib.pyplot as plt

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

if __name__ == "__main__":
    run_task3()