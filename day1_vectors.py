
# Vector can be define as the ordered collection of numbers. 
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