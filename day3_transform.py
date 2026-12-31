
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



def transform(v, matrix):
    """Apply a linear transformation to a vector v using the given matrix."""
    return [matrix[0][0] * v[0] + matrix[0][1] * v[1],
            matrix[1][0] * v[0] + matrix[1][1] * v[1]]

print(transform([1, 1], [[2, 0], [0, 3]]))  