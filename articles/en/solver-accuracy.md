# Accuracy and how to check it

> A result has three kinds of error: the model leaves something out, the input values are uncertain, and the solution method rounds and approximates. Only the last one is controlled by the tolerances.

## What is calculated

Measures of how well a result fulfils its own equations: the residual, the energy balance and the change from one period to the next.

## How it is calculated

**Energy balance.** In a circuit, the energy of the sources must be found again as heat or in inductors and capacitors. Jouleon adds it up over the averaging window. What remains is the energy residual:

```
P_residual = P_sources − P_dissipated − ΔE_stored / T
```

It should be very small compared with the losses. The calculation details of a simulated run show it. The mean power of an element is its energy in this window divided by T.

**Steady state.** The residual is the largest difference between the beginning and the end of a period, relative to the value itself but at least to 1 V or 1 A. By default it must be below 0.000000001, and the losses of two periods in a row may differ by at most one millionth.

**Step length.** By default one step may have an error of one ten-thousandth of the largest value, see [integration over time](solver-integration.md).

**Your own check**

- Halve the largest time step, or divide the tolerance by ten. If the losses stay the same, the calculation is fine enough.
- For a 2D field calculate once more with a finer mesh. The result should hardly change, see [2D field solution](field-method.md).
- Compare the analytic mode with the simulated one. If they differ, look for an effect that only one of them contains.
- Check one number by hand, for example the conduction loss with I_rms² · R_DS(on).

**How Jouleon itself is checked.** Every formula is tested against a value that was derived independently: a closed solution, a published example or another program. Circuits are also compared with ngspice and other simulators.

## Assumptions and limits

- A small residual says that the equations are solved well. It does not say that they describe your hardware.
- In practice the input values often dominate. Typical datasheet values scatter, and switching energies depend on the layout and the gate driver.
- Jouleon replaces neither a measurement nor a certification.

## Sources

- Jouleon reference cases and comparison with other simulators: <https://github.com/jouleon/jouleon>
- E. Hairer, S. P. Nørsett, G. Wanner: Solving Ordinary Differential Equations I, 2nd ed., Springer 1993, ch. II.4
