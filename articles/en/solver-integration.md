# Integration over time

> In every time step, a capacitor or an inductor becomes a resistance with a source. The circuit is then solved like a DC circuit. An error estimate sets the length of the next step.

## What is calculated

The state of the circuit at the time t + h from that at the time t. The state holds all capacitor voltages and inductor currents.

## How it is calculated

**Trapezoidal rule.** The derivative over the step is taken as the mean of its values at the beginning and at the end. A capacitor becomes a conductance 2C/h with a current source, whose value is known from the last point:

```
i(t+h) = (2·C/h) · (v(t+h) − v(t)) − i(t)
```

An inductor follows in the same way with 2L/h:

```
v(t+h) = (2·L/h) · (i(t+h) − i(t)) − v(t)
```

So every step is one [linear system of equations](solver-linear.md). The rule adds no artificial damping: an ideal LC circuit keeps oscillating.

**Error and step length.** The error of one step follows from the third derivative of each state, which is estimated from the last points:

```
error ≈ h³/12 · |x‴|  ≤  abs_tol + rel_tol · max|x|
```

If a state misses the limit, the step is repeated with a shorter length. If all are well below it, the next step is longer, at most twice as long. In the first step after a switching instant there are no earlier points, so the step is also calculated in two halves and both results are compared.

**Special cases**

- **Circuits without switches and without non-linear L or C**, whose sources are constant or sine-shaped, use a method of fourth order (SDIRK4) where the error limits the step. It needs far fewer steps for a high accuracy.
- **Inductors without a conducting path**, for example a transformer winding while its diode blocks, would make the trapezoidal rule oscillate from step to step. There the backward Euler method is used, which damps this.
- **Real switching edges** with their MOSFET models use TR-BDF2, see [real switching edges](switching-edges.md).
- **Magnetic fields over time** use the backward Euler method, see [magnetic field over time](field-transient.md).

How the steps follow each other is described in [the kernel](kernel-circuit.md).

## Assumptions and limits

- The tolerance limits the error of one step, not that of the whole run. With many steps the errors add up, above all in circuits that oscillate with little damping.
- The largest step should resolve the fastest oscillation you want to see, with at least 20 steps per period as a rule of thumb.
- Values between two points are interpolated for the plots.

## Sources

- J. Vlach, K. Singhal: Computer Methods for Circuit Analysis and Design, 2nd ed., Van Nostrand Reinhold 1994, ch. 13
- E. Hairer, G. Wanner: Solving Ordinary Differential Equations II, 2nd ed., Springer 1996, ch. IV
