
"""
Introducing Classes for Linear Algebra Operations
"""

class Vector:
    def __init__(self, values):
        self.values = values

    def __add__(self, other):
        if len(self.values) != len(other.values):
            raise ValueError("Vectors must be of the same dimension to add.")
        return Vector([a + b for a, b in zip(self.values, other.values)])

    def __sub__(self, other):
        if len(self.values) != len(other.values):
            raise ValueError("Vectors must be of the same dimension to subtract.")
        return Vector([a - b for a, b in zip(self.values, other.values)])

    def dot(self, other):
        if len(self.values) != len(other.values):
            raise ValueError("Vectors must be of the same dimension to compute dot product.")
        return sum(a * b for a, b in zip(self.values, other.values))

    def length(self):
        return sum(a ** 2 for a in self.values) ** 0.5

    def __repr__(self):
        return f"Vector({self.values})"


if __name__ == "__main__":
    v1 = Vector([1, 2, 3])
    v2 = Vector([4, 5, 6])
    print("v1 + v2 =", v1 + v2)
    print("v1 - v2 =", v1 - v2)
    print("v1 . v2 =", v1.dot(v2))
    print("|v1| =", v1.length())