# LU decomposition in detail

> The LU decomposition is Gaussian elimination that remembers its steps. The kernel calculates it column by column, touches only entries that are not zero, and uses finished factors again as long as step length and switch states return.

## What is calculated

The factors L and U of the circuit matrix A, and with them the solution of A · x = b for every time step.

## How it is calculated

**A small example**

```
    | 2  1  0 |       | 1    0    0 |       | 2  1    0   |
A = | 1  3  1 |   L = | 0.5  1    0 |   U = | 0  2.5  1   |
    | 0  1  2 |       | 0    0.4  1 |       | 0  0    1.6 |
```

L holds the factors with which one row was subtracted from another: 0.5 = 1/2 and 0.4 = 1/2.5. For b = (4, 10, 8) the solution follows in two passes:

```
forward   L · y = b:   y_1 = 4
                       y_2 = 10 − 0.5·4  = 8
                       y_3 = 8 − 0.4·8   = 4.8
backward  U · x = y:   x_3 = 4.8/1.6     = 3
                       x_2 = (8 − 1·3)/2.5 = 2
                       x_1 = (4 − 1·2)/2 = 1
```

The decomposition is the expensive part. Both passes together cost little, and they are all that is needed for a new b.

**One column of a sparse matrix.** Column k of L and U depends only on the columns before it:

```
x = column k of A
for every finished column s that x reaches, in order:
    x = x − x_s · L(:, s)
U(1…k, k) = x(1…k)
L(below k, k) = x(below k) / pivot
```

Which columns are reached follows from the positions of the entries alone. A depth-first search finds them first, so the zeros never cost time.

**Choice of the pivot.** The pivot is divided by. A tiny one would magnify rounding errors. The kernel takes the diagonal entry if it has at least a tenth of the largest magnitude in the column, because this keeps the matrix sparse. Otherwise it takes the largest entry. If even that is practically zero, the matrix is singular and the run stops.

**Order of the unknowns.** Elimination creates new entries. The unknown with the fewest connections is eliminated first (minimum degree). This order is only determined once for a circuit, because the positions of the entries stay the same.

**What is used again**

- **Same step length and switch states:** the stored factors. Up to 64 combinations are kept.
- **Same switch states, other length,** for example a step that ends at a diode change: the new values are put into the old pattern with the old order of the pivots. Every pivot is checked again, and if one fails, the decomposition starts anew.
- **A system that returns very often** in a linear circuit: the solution is calculated once for every input value alone. From then on a step is only one multiplication of this matrix with the state and the sources.

## Assumptions and limits

- Below 8 unknowns the matrix is treated as full, because the search for zeros would cost more than it saves.
- Before the decomposition rows and columns are scaled with powers of two, see [solving linear systems](solver-linear.md).
- The decomposition is not improved afterwards by a further iteration. The accuracy comes from the scaling and the pivots.

## Sources

- J. R. Gilbert, T. Peierls: Sparse partial pivoting in time proportional to arithmetic operations, SIAM J. Sci. Stat. Comput. 9(5), 1988
- T. A. Davis, E. Palamadai Natarajan: Algorithm 907: KLU, ACM Trans. Math. Softw. 37(3), 2010
- A. George, J. W. H. Liu: The evolution of the minimum degree ordering algorithm, SIAM Rev. 31(1), 1989
- L. O. Chua, P.-M. Lin: Computer-Aided Analysis of Electronic Circuits, Prentice-Hall 1975, ch. 8 and 10
- Source code: <https://github.com/jouleon/jouleon-core/blob/main/src/circuit/sparse.rs>
