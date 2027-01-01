# Surrogate model for the optimiser

> A fast replacement model learns from a few complete calculations how the result depends on the parameters and proposes the next points. Every number that is shown as a result comes from a complete calculation, never from the surrogate model.

## What is calculated

The best set of parameters with few complete calculations, useful when each of them is a simulation that takes long.

## How it is calculated

- **Start:** points spread evenly over the whole range (Latin hypercube) are calculated completely.
- **Learn:** a smooth function is laid through all points. The default is an interpolation with radial basis functions; an ensemble of small neural networks can be chosen instead.
- **Propose:** the minimum is looked for on this function, which costs almost nothing.
- **Check:** the most promising points and those where the function is least certain are calculated completely.
- **Repeat** until prediction and calculation agree at the best point within about 1 %, at most five rounds.

The radial basis function interpolation with the distance r to every known point:

```
s(x) = Σ w_i · r_i³ + (linear part)
```

For converters whose simulation takes long, the model learns the difference between simulation and analytic formulas. This difference is smoother, so fewer simulations are enough.

## Assumptions and limits

- Estimates of the surrogate model are marked as such and are only for orientation.
- With many parameters or sudden jumps in the result more points are needed.
- As with every [optimiser](optimizer.md), the best point found need not be the best one that exists.

## Sources

- H.-M. Gutmann: A radial basis function method for global optimization, J. Global Optim. 19, 2001
- M. D. McKay, R. J. Beckman, W. J. Conover: A comparison of three methods for selecting values of input variables, Technometrics 21(2), 1979
- M. C. Kennedy, A. O'Hagan: Predicting the output from a complex computer code when fast approximations are available, Biometrika 87(1), 2000
