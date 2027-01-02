"""
Day 4: Matrix Multiplication
RULE: A * B WORKS ONLY IF THE NUMBER OF COLUMNS IN A IS EQUAL TO THE NUMBER OF ROWS IN B.
    Result size = (rows of A) * (columns of B).
    Entry [i][j] = row i of A · column j of B

    Meaning: matrix multiplication = doing two transformations one after another
    (called COMPOSITION).

 Read right to left: in S * R * v, R acts on v first, then S.
 Order matters:      R * S ≠ S * R
 ML link: a neural network is W2 @ (W1 @ x) -> stacked layers = composition.

"""

from day3_transform import transform, plot_square


def matrix_multiply(A, B):
    """Multiply two matrices A and B."""
    # Check if multiplication is possible
    if len(A[0]) != len(B):
        raise ValueError("Number of columns in A must be equal to number of rows in B.")

    # Initialize result matrix with zeros
    result = [[0 for _ in range(len(B[0]))] for _ in range(len(A))]

    # Perform multiplication
    for i in range(len(A)):
        for j in range(len(B[0])):
            for k in range(len(B)):
                result[i][j] += A[i][k] * B[k][j]

    return result

if __name__ == "__main__":
    # 1. Basic test
    print(matrix_multiply([[1, 2], [3, 4]], [[5, 6], [7, 8]]))   # [[19, 22], [43, 50]]

    # 2. Composition: rotate and shear
    R = [[0, -1], [1, 0]]  # 90 degree rotation
    S = [[1, 1], [0, 1]]   # shear


    SR = matrix_multiply(S, R)
    RS = matrix_multiply(R, S)

    print("SR:", SR)
    print("RS:", RS)
    print(SR == RS)  # False

    #3. Composition Check : doing R then S step by step = using the one combined matrix S × R

    v  = [1, 2]
    step_by_step = transform(transform(v, R), S)  # R first, then S
    combined = transform(v, SR)  # One Matrix does both transformations

    # 4. Size check: this should raise an error
    try:
        matrix_multiply([[1, 2, 3]], [[1, 2, 3]])  # 1×3 times 1×3: not allowed
    except ValueError as e:
        print("Error:", e)

    # 5. See the order difference
    plot_square(SR, "S x R: rotate first, then shear")
    plot_square(RS, "R x S: shear first, then rotate")




    