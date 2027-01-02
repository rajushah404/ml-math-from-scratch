"""
Here is the code for calculating the determinant of a matrix in Python:
"""

import numpy as np

def determinant(matrix):
    n = len(matrix)
    if n == 1:
        return matrix[0][0]
    if n == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]

    total = 0
    for col in range(n):
        # smaller matrix: remove row 0 and this column
        minor = [row[:col] + row[col + 1:] for row in matrix[1:]]
        sign = 1 if col % 2 == 0 else -1          # + - + - pattern
        total += sign * matrix[0][col] * determinant(minor)
    return total


if __name__ == "__main__":
    import numpy as np
    tests = {
        "stretch": [[2, 0], [0, 3]],    # 6
        "rotate":  [[0, -1], [1, 0]],   # 1  <- check your paper answer!
        "shear":   [[1, 1], [0, 1]],    # 1
        "squash":  [[1, 2], [2, 4]],    # 0
        "flip":    [[0, 1], [1, 0]],    # -1
    }
    for name, M in tests.items():
        print(name, determinant(M), round(np.linalg.det(np.array(M))))

    for name, M in tests.items():
        print(name)