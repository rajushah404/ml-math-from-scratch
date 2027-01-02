"""
Linear Algebra From Scratch: Vector and Matrix classes
Built in Week 1 of my ML journey (Days 1 to 5 combined).
"""


class Vector:
    def __init__(self, values):
        self.values = values            # e.g. [3, 4]

    def _check_same_size(self, other):
        if len(self.values) != len(other.values):
            raise ValueError("Vectors must be of the same dimension.")

    # --- Day 1: add, subtract, scale, length ---
    def __add__(self, other):           # lets you write v + w
        self._check_same_size(other)
        return Vector([a + b for a, b in zip(self.values, other.values)])

    def add(self, other):               # lets you write v.add(w)
        return self + other

    def __sub__(self, other):           # lets you write v - w
        self._check_same_size(other)
        return Vector([a - b for a, b in zip(self.values, other.values)])

    def scale(self, c):                 # c · v
        return Vector([c * a for a in self.values])

    def __mul__(self, c):               # lets you write v * 3
        return self.scale(c)

    def length(self):                   # √(v · v)
        return self.dot(self) ** 0.5

    # --- Day 5: dot product, cosine similarity ---
    def dot(self, other):
        self._check_same_size(other)
        return sum(a * b for a, b in zip(self.values, other.values))

    def cosine_similarity(self, other):
        lengths = self.length() * other.length()
        if lengths == 0:
            raise ValueError("Vectors must have non-zero length.")
        return self.dot(other) / lengths

    def __repr__(self):                 # how print() shows it
        return f"Vector({self.values})"


class Matrix:
    def __init__(self, rows):
        self.rows = rows                # written ROW by ROW, e.g. [[0, -1], [1, 0]]

    # --- Day 3: matrix × vector (transformation) ---
    def mat_vec(self, v):
        # one output number per row: row · v
        return Vector([Vector(row).dot(v) for row in self.rows])

    # --- Rows become columns ---
    def transpose(self):
        num_cols = len(self.rows[0])
        return Matrix([[row[j] for row in self.rows] for j in range(num_cols)])

    # --- Day 4: matrix × matrix (composition) ---
    def mat_mul(self, other):
        if len(self.rows[0]) != len(other.rows):
            raise ValueError("Columns of A must equal rows of B.")
        other_cols = other.transpose().rows           # columns of B, as lists
        return Matrix([
            [Vector(row).dot(Vector(col)) for col in other_cols]   # row i · column j
            for row in self.rows
        ])

    def __matmul__(self, other):        # lets you write A @ B  or  A @ v
        if isinstance(other, Vector):
            return self.mat_vec(other)
        return self.mat_mul(other)

    def __repr__(self):
        return f"Matrix({self.rows})"


if __name__ == "__main__":
    # Vector
    v = Vector([2, 1])
    w = Vector([1, 3])
    print(v + w)                                  # Vector([3, 4])
    print(v.add(w))                               # Vector([3, 4])
    print(v - w)                                  # Vector([1, -2])
    print(v * 3)                                  # Vector([6, 3])
    print(v.dot(w))                               # 5
    print(Vector([3, 4]).length())                # 5.0
    print(Vector([1, 0]).cosine_similarity(Vector([0, 1])))   # 0.0

    # Matrix
    R = Matrix([[0, -1], [1, 0]])                 # rotate 90° left
    S = Matrix([[1, 1], [0, 1]])                  # shear
    print(R.mat_vec(Vector([1, 0])))              # Vector([0, 1])   -> î lands at column 1
    print(R @ Vector([0, 1]))                     # Vector([-1, 0])  -> ĵ lands at column 2
    print(R.transpose())                          # Matrix([[0, 1], [-1, 0]])
    print(S.mat_mul(R))                           # Matrix([[1, -1], [1, 0]])
    print(R @ S)                                  # Matrix([[0, -1], [1, 1]])  -> different!