# Solving non-linear equations

> Where a value depends on the result itself, there is no direct solution. Jouleon starts with an estimate and improves it until the remaining error is small: with Newton's method, or by repeating the calculation with the last result.

## What is calculated

Solutions of equations whose coefficients depend on the solution: iron in a magnetic field, transistor models, the steady state of a converter, and losses that depend on the temperature.

## How it is calculated

**Newton's method.** F(x) is the error of an estimate x. Near the estimate F is replaced by its tangent, and the zero of the tangent is the next estimate. J holds the derivatives of F:

```
J(x) · Δx = −F(x)        x → x + λ · Δx
```

Every round is one [linear system of equations](solver-linear.md). Near the solution the number of correct digits roughly doubles per round. If a full step (λ = 1) does not reduce the error, a part of it is tried, for example half.

Jouleon uses it for

- the magnetic field with a B-H curve, see [magnetic field](field-magnetic.md),
- the MOSFET models of [real switching edges](switching-edges.md), in every time step,
- the [steady state](steady-state.md) (shooting), where x is the state at the beginning of a period.

**Fixed-point iteration.** The losses P depend on the junction temperature T_j, and T_j depends on the losses. The last result is simply put in again. Z stands for the thermal network:

```
T_j → T_a + Z · P(T_j)
```

It stops when the temperatures change by less than 0.000001 K. With several devices the earlier rounds are used to shorten the way (Anderson acceleration). The iteration only converges if the heat sink removes more additional heat than the losses add, see [junction temperature](junction-temperature.md).

**Characteristics made of straight lines.** A saturating inductor follows a table with straight lines between its points. On one line the circuit is linear. Jouleon solves with one line, checks whether the result lies on it, and otherwise goes on to the next line, see [non-linear L and C](nonlinear-lc.md).

## Assumptions and limits

- Both methods have a limit for the number of rounds. If it is reached, Jouleon reports an error and not the last estimate.
- A non-linear problem can have several solutions. Found is the one that the starting point leads to.

## Sources

- C. T. Kelley: Iterative Methods for Linear and Nonlinear Equations, SIAM 1995
- P. Deuflhard: Newton Methods for Nonlinear Problems, Springer 2004
- H. F. Walker, P. Ni: Anderson Acceleration for Fixed-Point Iterations, SIAM J. Numer. Anal. 49, 2011
- J. Katzenelson: An algorithm for solving nonlinear resistor networks, Bell Syst. Tech. J. 44(8), 1965
