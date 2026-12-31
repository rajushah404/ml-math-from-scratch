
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





# Vector Subtraction is the operation performed in the vector that takes two vectors and produces a third vector that represents the difference between them.

def sub(v, w):
    result = []
    for i in range(len(v)):
        result.append(v[i] - w[i])
    return result




# Scalar Multiplication: This operation involves multiplying a vector by a scalar (a single number).
def scalar_multiply(c, v):
    result = []
    for i in range(len(v)):
        result.append(c * v[i])
    return result




#Vector Length: The length (or magnitude) of a vector is a measure of how long the vector is. It can be calculated using the Pythagorean theorem.

def vector_length(v):
    length = 0
    for i in range(len(v)):
        length += v[i] ** 2 
    return length ** 0.5






if __name__ == "__main__":
    # Example usage of the vector operations
    v1 = [1, 2]
    v2 = [3, 4]
    
    print("Addition:", add(v1, v2))  # Output: [4, 6]
    print("Subtraction:", sub(v1, v2))  # Output: [-2, -2]
    print("Scalar Multiplication:", scalar_multiply(2, v1))  # Output: [2, 4]
    print("Vector Length:", vector_length(v1))  # Output: 2.23606797749979