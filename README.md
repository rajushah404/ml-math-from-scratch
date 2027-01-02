# Linear Algebra From Scratch

My Week 1 project on the road to becoming an ML engineer: vectors and matrices built in **pure Python**, then tested against NumPy.

No libraries for the maths itself. Every operation is written by hand, so I understand what happens inside tools like NumPy and PyTorch.

## What's inside

| File | Topic | What it has |
| --- | --- | --- |
| `day1_vectors.py` | Vectors | add, subtract, scale, length |
| `day2_span.py` | Span and basis | linear combination, span, rank |
| `day3_transform.py` | Linear transformations | matrix × vector, square plots |
| `day4_matmul.py` | Matrix multiplication | composition, order test, size check |
| `day5_dot.py` | Dot product | dot product, length, cosine similarity, sentence similarity |
| `linalg.py` | Everything combined | `Vector` and `Matrix` classes |
| `demo.ipynb` | Demo | 8 tests against NumPy + all plots |

## What I learned (in my own words)

### Vectors

 Vector can be defined as the ordered collection of numbers. 
 It can be represented as a list or an array. In mathematics, 
 vectors are often represented as arrows in space, with both magnitude and direction. 
 In programming, vectors can be implemented using various data structures, 
 such as lists, arrays, or specialized vector classes.

### Span and basis

 Linear combination: scale some vectors, then add them  ->  a·v + b·w
 Span: every vector you can reach by scaling and adding your vectors
 Dependent: one vector is a scaled copy of the other (same line, no new direction)
 Basis: independent vectors that span the whole space (in 2D you need exactly 2)

### Matrices as transformations

 Transform :- Linear Transformation is the movement of a vector from one position to another. 
 It is a function that takes a vector as input and produces another vector as output. 
 The transformation can be represented by a matrix, which when multiplied with the input vector, gives the output vector.
 Linear means:
   1. Grid lines stay straight, parallel and evenly spaced
   2. The origin (0, 0) does not move

 Key idea: a matrix's columns tell where î and ĵ land
   column 1 = where î = [1, 0] lands
   column 2 = where ĵ = [0, 1] lands

 In code, [[a, b], [c, d]] is written ROW by ROW -> columns are [a, c] and [b, d]

### Matrix multiplication

RULE: A * B WORKS ONLY IF THE NUMBER OF COLUMNS IN A IS EQUAL TO THE NUMBER OF ROWS IN B.
    Result size = (rows of A) * (columns of B).
    Entry [i][j] = row i of A · column j of B

    Meaning: matrix multiplication = doing two transformations one after another
    (called COMPOSITION).

 Read right to left: in S * R * v, R acts on v first, then S.
 Order matters:      R * S ≠ S * R
 ML link: a neural network is W2 @ (W1 @ x) -> stacked layers = composition.

### Dot product and cosine similarity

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


## Pictures

**Span:** independent vectors fill the plane, dependent vectors only make a line.

![span independent](images/span_independent.png)
![span dependent](images/span_dependent.png)

**Transformations:** blue = before, red = after.

![stretch](images/stretch.png)
![rotate](images/rotate_90.png)
![shear](images/shear.png)

**Order matters:** rotate-then-shear is not the same as shear-then-rotate.

![S x R](images/s_times_r.png)
![R x S](images/r_times_s.png)

## Tests

All 8 tests in `demo.ipynb` compare my code with NumPy and pass:

```
add        True
scale      True
dot        True
length     True
mat_vec    True
transpose  True
S x R      True
R x S      True
```

## Why this matters for ML

## Why this matters for ML

- **Data is vectors:** Every row of data is a vector. In AI, words and sentences also become vectors.
- **Layers are matrices:** A neural network layer is a matrix that transforms a vector, just like my `transform` function from Day 3.
- **Many layers = composition:** A network with many layers does transformations one after another, like my Day 4 matrix multiplication. Changing the order changes the result.
- **Similarity = meaning:** AI search turns questions and documents into vectors and uses cosine similarity to find the most similar ones, like my Day 5 sentence example.

## How to run

```
pip install numpy matplotlib
python linalg.py
```

Then open `demo.ipynb` and click **Run All**.

## Resources I used

- [3Blue1Brown: Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab)
- [Mathematics for Machine Learning (free book)](https://mml-book.com)
- [Kaggle Learn: Python](https://www.kaggle.com/learn/python)

## Next

Week 2: determinant, inverse, eigenvectors, SVD, and PCA built from scratch.
