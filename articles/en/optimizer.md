# Parameter sweep and optimiser

> Every point is a complete calculation of the project. A sweep calculates a grid, the optimiser looks for the best point with as few calculations as possible. Limits such as the highest junction temperature are checked at every point.

## What is calculated

Losses, temperatures and other results over one to three parameters, the best set of parameters for a goal, and the front of the best compromises between two goals.

## How it is calculated

**Sweep.** All combinations of the chosen values are calculated.

**Optimiser.** For one parameter the interval is narrowed step by step (golden section and parabola after Brent). For two to four parameters the Nelder–Mead method moves a simplex of points towards the minimum. Whole numbers, such as turns or parallel parts, are tried one by one.

**Limits** have the form g ≤ 0, for example:

```
g = T_j − T_j,max
```

A point that violates a limit is rejected or gets a penalty that grows with the square of the violation.

**Pareto front.** Of all calculated points those remain for which no other one is better in both goals at once.

If a single calculation takes long, a surrogate model can choose the points, see [surrogate model](surrogate.md).

## Assumptions and limits

- The methods find a local minimum. Start a sweep first to see whether there are several.
- The result is the best point for the model. What the model does not know, such as cost or noise, does not count.
- A point whose calculation fails is skipped and listed.

## Sources

- J. C. Lagarias, J. A. Reeds, M. H. Wright, P. E. Wright: Convergence properties of the Nelder–Mead simplex method in low dimensions, SIAM J. Optim. 9, 1998
- R. P. Brent: Algorithms for Minimization without Derivatives, Prentice-Hall 1973
