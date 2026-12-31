
# Vector can be defined as the ordered collection of numbers. 
# It can be represented as a list or an array. In mathematics, 
# vectors are often represented as arrows in space, with both magnitude and direction. 
# In programming, vectors can be implemented using various data structures, 
# such as lists, arrays, or specialized vector classes.



#operations on vectors

# Vector addition: The sum of two vectors is obtained by adding their corresponding components.

def add(v, w):
    result = []
    for i in range(len(v)):
        result.append(v[i] + w[i])
    return result


print(add([1, 2], [4, 5]))  # Output: [5, 7]


# Vector Subtraction is the operation performed in the vector that takes two vectors and produces a third vector that represents the difference between them.

def sub(v, w):
    result = []
    for i in range(len(v)):
        result.append(v[i] - w[i])
    return result

print(sub([1, 2], [4, 5]))  # Output: [-3, -3]


# Scalar Multiplication: This operation involves multiplying a vector by a scalar (a single number).
def scalar_multiply(c, v):
    result = []
    for i in range(len(v)):
        result.append(c * v[i])
    return result

print(scalar_multiply(3, [1, 2]))  # Output: [3, 6]


#Vector Length: The length (or magnitude) of a vector is a measure of how long the vector is. It can be calculated using the Pythagorean theorem.

def vector_length(v):
    length = 0
    for i in range(len(v)):
        length += v[i] ** 2 
    return length ** 0.5

print(vector_length([3, 4]))  # Output: 5.0