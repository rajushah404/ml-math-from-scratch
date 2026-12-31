# Day 2: Linear Combination, Span, Basis
#
# Linear combination: scale some vectors, then add them  ->  a·v + b·w
# Span: every vector you can reach by scaling and adding your vectors
# Dependent: one vector is a scaled copy of the other (same line, no new direction)
# Basis: independent vectors that span the whole space (in 2D you need exactly 2)




import numpy as np
import matplotlib.pyplot as plt
from day1_vectors import add, scalar_multiply


# 1. Linear combination of two vectors
def linear_combination(v, w, a, b):
    scaled_v = scalar_multiply(a, v)
    scaled_w = scalar_multiply(b, w)
    return add(scaled_v, scaled_w)




# 2. Span of two vectors
def span(v, w, limit=3):
    points = []
    for a in range(-limit, limit + 1):        # a = -3, -2, ... 3
        for b in range(-limit, limit + 1):    # for EACH a, try every b
            points.append(linear_combination(a, v, b, w))
    return points


# 3. Plot the span so we can see it 

def plot_span(v, w, title):
    points = span(v, w)
    xs = [p[0] for p in points]   # all the x axis values of the points in the span
    ys = [p[1] for p in points]     # all thr y axis values of the points in the span
    plt.scatter(xs, ys, s = 0.5)
    plt.title(title)
    plt.axis('equal')   # keep squares square
    plt.grid(True)
    plt.show()



# Ranking How many truly different directions ?

def rank(v, w):
    matrix = np.column_stack((v, w))  # stack the vectors as columns in a matrix
    return np.linalg.matrix_rank(matrix)  # compute the rank of the matrix


if __name__ == "__main__":
    # Linear combination: build [3, 5] from [1, 1] and [1, 2]
    print(linear_combination(1, [1, 1], 2, [1, 2]))   # [3, 5]

    # Span: 7 values of a × 7 values of b = 49 points
    print(len(span([1, 2], [3, 4])))                  # 49

    # Independent vs dependent
    print(rank([1, 0], [1, 2]))   # 2 -> independent (fills the plane)
    print(rank([1, 2], [2, 4]))   # 1 -> dependent (only a line)

    # See it
    plot_span([1, 0], [1, 2], "Different directions: fills the plane")
    plot_span([1, 2], [2, 4], "Same direction: only a line")