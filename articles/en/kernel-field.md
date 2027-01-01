# The field solver in detail

> Every triangle gives a small 3 × 3 matrix that follows from its shape and its material. All of them are added into one large matrix. Halving the mesh again and again gives an order in which this matrix can be factorised quickly.

## What is calculated

The potential at every corner of the mesh, as an example for the magnetic field. The other fields of jouleon-fem2d use the same steps with other materials and sources.

## How it is calculated

**1. Weak form.** For the magnetic field of currents perpendicular to the plane, A is the vector potential, ν = 1/μ and J the current density:

```
−div(ν · grad A) = J
```

The equation is not fulfilled at every point but on average, weighted with one function per corner. Such a function is 1 at its own corner, 0 at all others and linear in between.

**2. One triangle.** With the corners (x_i, y_i) and the area S the gradient of the function of corner i is constant:

```
grad λ_i = (y_j − y_k,  x_k − x_j) / (2·S)
K_ij     = ν · S · (grad λ_i · grad λ_j)
b_i      = J · S / 3
```

For a right triangle with the legs 2 and 1 and ν = 1 this gives

```
    |  1.25  −0.25  −1 |
K = | −0.25   0.25   0 |
    | −1      0      1 |
```

Every row adds up to zero, because a constant potential has no field.

**3. Putting together.** Each entry K_ij is added at the row and column of its two corners. Corners that share no triangle have a zero there. So a row has only about seven entries, however large the mesh is.

**4. Boundary.** Where the potential is given, for example A = 0 at the outer edge, the corner is no longer unknown and its known part moves to the right-hand side. Where nothing is given, the field lines meet the edge at a right angle.

**5. Order by halving.** A narrow strip of corners divides the mesh into two halves that have no direct connection. Each half is divided again, down to groups of 8 corners. The halves are eliminated first and the strips last, so new entries only arise within the groups and strips.

**6. Decomposition in fronts.** Every group and every strip becomes a small full matrix (front). Its corners are eliminated, and the remainder for the neighbours is passed on to the next larger strip:

```
| F_11  F_12 |        F_11 = L · D · Lᵀ
| F_21  F_22 |        remainder = F_22 − F_21 · F_11⁻¹ · F_12
```

For n corners this needs about n^1.5 operations, where a full matrix would need n³.

**7. Check.** The solution goes through a conjugate gradient iteration, which compares K · u with b and corrects rounding errors. If the error that remains is too large, there is an error message and no picture.

With eddy currents the matrix becomes complex (K + j·ω·M) and the steps stay the same. With a B-H curve steps 2 to 7 are repeated with [Newton's method](solver-newton.md).

## Assumptions and limits

- Linear functions give a constant field on each triangle. Jumps between neighbouring triangles in the picture show how coarse the mesh is.
- The decomposition has a memory limit of 256 MB on a computer and 48 MB on a phone or in the browser. Beyond it, an incomplete decomposition with more iterations takes over, see [solving linear systems](solver-linear.md).
- The general limits are described under [2D field solution](field-method.md).

## Sources

- J. Jin: The Finite Element Method in Electromagnetics, 3rd ed., Wiley 2014, ch. 4
- A. George: Nested dissection of a regular finite element mesh, SIAM J. Numer. Anal. 10, 1973
- I. S. Duff, J. K. Reid: The multifrontal solution of indefinite sparse symmetric linear equations, ACM Trans. Math. Softw. 9, 1983
- Source code: <https://github.com/jouleon/jouleon-fem2d/blob/main/src/direct.rs>
