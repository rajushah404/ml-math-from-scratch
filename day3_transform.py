
# Transform :- Linear Transformation is the movement of a vector from one position to another. 
# It is a function that takes a vector as input and produces another vector as output. 
# The transformation can be represented by a matrix, which when multiplied with the input vector, gives the output vector.
#
# Linear means:
#   1. Grid lines stay straight, parallel and evenly spaced
#   2. The origin (0, 0) does not move
#
# Key idea: a matrix's columns tell where î and ĵ land
#   column 1 = where î = [1, 0] lands
#   column 2 = where ĵ = [0, 1] lands
#
# In code, [[a, b], [c, d]] is written ROW by ROW -> columns are [a, c] and [b, d]

import matplotlib.pyplot as plt

def transform(v, matrix):
    result = []
    for Row in matrix:
        total = 0
        for i in range(len(Row)):
            total += Row[i] * v[i]
        result.append(total)
    return result







def plot_square (matrix, title):
    # The 4 corners of a unit square (5th point repeats the first to close the shape)
    corners = [[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]]

    # Move every corner of the square using the transformation matrix
    move = [transform(corner, matrix) for corner in corners]

    # Before: blue 
    plt.plot([corner[0] for corner in corners], [corner[1] for corner in corners], 'b-', label='Before')

    # After: red
    plt.plot([corner[0] for corner in move], [corner[1] for corner in move], 'r-', label='After')

    plt.legend()
    plt.title(title)
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.axis('equal')
    plt.grid(True)
    plt.show()



if __name__ == "__main__":
    # Basic test
    print(transform([1, 1], [[2, 0], [0, 3]]))   # [2, 3]

    # Rotation check: where do î and ĵ land?
    R = [[0, -1], [1, 0]]          # rotate 90° left (columns [0, 1] and [-1, 0])
    print(transform([1, 0], R))    # [0, 1]   -> î lands at column 1
    print(transform([0, 1], R))    # [-1, 0]  -> ĵ lands at column 2
        # See the three famous transformations
    plot_square([[2, 0], [0, 3]], "Stretch: 2x wide, 3x tall")
    plot_square([[0, -1], [1, 0]], "Rotate 90° left")
    plot_square([[1, 1], [0, 1]], "Shear: top slides right")