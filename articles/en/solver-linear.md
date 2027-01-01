# Solving linear systems of equations

> Every calculation ends in linear systems of equations. Jouleon splits the matrix into two triangular factors, with which the solution follows line by line. The factors are kept, so a system with the same matrix is solved again at little cost.

## What is calculated

The solution x of A · x = b, for circuits with a few to some thousand unknowns and for 2D fields with up to many hundred thousand.

## How it is calculated

**Circuits: LU decomposition**

```
P · A · Q = L · U        L · y = P · b        U · z = y        x = Q · z
```

L has entries only on and below the diagonal, U only on and above it. P and Q change the order of the rows and columns.

- **Scaling.** The matrix mixes conductances, resistances and plain numbers. Its rows and columns are first multiplied by powers of two, so that all entries have a similar size. This adds no rounding error.
- **Small systems**, below 8 unknowns, are factorised as a full matrix. The largest entry of a column becomes its pivot.
- **Larger systems** are factorised as a sparse matrix. The order of the unknowns is chosen so that few new entries arise (minimum degree). Then L and U are calculated column by column (Gilbert and Peierls), and only non-zero entries cost time.
- **Use again.** The matrix of a time step depends only on the step length and on the states of the switches. Jouleon keeps the factors of these combinations and takes the step lengths from a fixed ladder, so that they occur again.

**2D fields: LDLᵀ decomposition**

```
K = L · D · Lᵀ
```

The matrix of the field is symmetric, so one factor is enough. The mesh is cut into halves again and again (nested dissection), and the cuts are eliminated last. This keeps the factor small. The factors then start a conjugate gradient iteration, which removes the rounding errors. It usually ends after one to three rounds, when the remaining error is below a given fraction of the right-hand side.

If the factors do not fit into the memory that is reserved for them, an incomplete decomposition takes their place. The iteration then needs more rounds and reaches the same tolerance.

More about both: [LU decomposition in detail](kernel-lu.md) and [the field solver in detail](kernel-field.md).

## Assumptions and limits

- Calculations use numbers with about 16 digits (double precision). Very different values in one circuit, such as 1 µΩ next to 1 GΩ, cost some of them.
- If a pivot is practically zero, the system has no unique solution. Jouleon stops with an error and gives no result.
- The time for a field grows a little faster than the number of triangles.

## Sources

- G. H. Golub, C. F. Van Loan: Matrix Computations, 4th ed., Johns Hopkins 2013, ch. 3
- J. R. Gilbert, T. Peierls: Sparse partial pivoting in time proportional to arithmetic operations, SIAM J. Sci. Stat. Comput. 9(5), 1988
- T. A. Davis, E. Palamadai Natarajan: Algorithm 907: KLU, ACM Trans. Math. Softw. 37(3), 2010
- A. George: Nested dissection of a regular finite element mesh, SIAM J. Numer. Anal. 10, 1973
- J. W. H. Liu: The multifrontal method for sparse matrix solution, SIAM Rev. 34, 1992
