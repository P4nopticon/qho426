import matplotlib.pyplot as plt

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

if __name__ == "__main__":
    small()
    medium()
    large()
    plt.axis("equal")
    plt.show()