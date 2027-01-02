"""
Dot Product :- It take two vector and return a scalar value. It is calculated by multiplying corresponding elements of the vectors and summing the results.

length of a vector :- It is the square root of the sum of the squares of its components. For a vector A = [a1, a2, ..., an], 
the length ||A|| is calculated as sqrt(a1^2 + a2^2 + ... + an^2).


cosine_similarity :- we can get it by dividing the dot product of two vectors by the product of their length. 
                    It measures the cosine of the angle between two vectors, providing a measure of similarity between them. 
                    The formula for cosine similarity is: dot_product(A, B) / (||A|| * ||B||)

Meaning of the dot product's sign:
    positive -> pointing roughly the same way
    zero     -> perpendicular (90°)
    negative -> pointing roughly opposite ways

Cosine similarity is always between -1 and 1:
    1 = same direction, 0 = unrelated, -1 = opposite

Why cosine instead of the plain dot product?
    The dot product grows with length. Cosine only compares direction,
    and in AI, direction = meaning.

ML link: AI turns words and sentences into vectors (embeddings).
    Search engines and RAG use cosine similarity to find the most similar ones.


"""

# CODE 

def dot_product(A, B):
    """Calculate the dot product of two vectors A and B."""
    if len(A) != len(B):
        raise ValueError("Vectors must be of the same length.")
    
    return sum(a * b for a, b in zip(A, B))

def vector_length(v):
    """Calculate the length of a vector."""
    return sum(x ** 2 for x in v) ** 0.5

def cosine_similarity(A, B):
    """Calculate the cosine similarity between two vectors A and B."""
    dot_prod = dot_product(A, B)
    len_A = vector_length(A)
    len_B = vector_length(B)
    
    if len_A == 0 or len_B == 0:
        raise ValueError("Vectors must have non-zero length.")
    
    return dot_prod / (len_A * len_B)


if __name__ == "__main__":
    print(dot_product([2, 1], [1, 3]))
    print(vector_length([3, 4]))
    print(cosine_similarity([1, 0], [0, 1]))
    print(cosine_similarity([1, 1], [2, 2]))   # 1.0 -> same direction
    print(dot_product([3, 4], [-3, -4]))       # -25 -> opposite directions\
    sentences = ["i love learning ai", "i love learning math", "the weather is cold today"]
    words = sorted(set(" ".join(sentences).split()))
    print("Words:", words)
    def to_vector(sentence):
        return [sentence.split().count(w) for w in words]

    vecs = [to_vector(s) for s in sentences]
    print("1 vs 2:", cosine_similarity(vecs[0], vecs[1]))   # about 0.75
    print("1 vs 3:", cosine_similarity(vecs[0], vecs[2]))   # 0.0