
# Matrix Multiplication is the process of multiplying two matrices to produce a third matrix. The number of columns in the first matrix must be equal to the number of rows in the second matrix for the multiplication to be valid. The resulting matrix will have dimensions equal to the number of rows of the first matrix and the number of columns of the second matrix.

def matrix_multiply(A, B):
    # Get the number of rows and columns for both matrices
    rows_A = len(A)
    cols_A = len(A[0]) if rows_A > 0 else 0
    rows_B = len(B)
    cols_B = len(B[0]) if rows_B > 0 else 0

    # Check if multiplication is possible
    if cols_A != rows_B:
        raise ValueError("Number of columns in A must be equal to number of rows in B")

    # Initialize the result matrix with zeros
    result = [[0 for _ in range(cols_B)] for _ in range(rows_A)]

    # Perform matrix multiplication
    for i in range(rows_A):
        for j in range(cols_B):
            for k in range(cols_A):  # or range(rows_B), since cols_A == rows_B
                result[i][j] += A[i][k] * B[k][j]

    return result


print(matrix_multiply([[1, 2], [3, 4]], [[5, 6], [7, 8]]))  # Output: [[19, 22], [43, 50]]