

# Span is all the all the possible vector that can be formed by scaling and adding the vectors in a given set. 
# In other words, the span of a set of vectors is the collection of all linear combinations of those vectors.





from day1_vectors import scalar_multiply


def span(vectors):
    # Initialize an empty list to store the span
    span_vectors = []
    
    # Iterate through each vector in the input list
    for vector in vectors:
        # For each vector, we can scale it by any scalar (for simplicity, we will use integers from -10 to 10)
        for scalar in range(-10, 11):
            scaled_vector = scalar_multiply(scalar, vector)
            span_vectors.append(scaled_vector)
    
    return span_vectors

print(span([[1, 2], [3, 4]]))  # Output: All possible linear combinations of the vectors [1, 2] and [3, 4]