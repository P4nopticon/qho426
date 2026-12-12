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

if __name__ == "__main__":
    run_task1()