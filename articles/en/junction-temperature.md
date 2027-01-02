# Junction temperature

> Losses depend on the junction temperature, and the junction temperature depends on the losses. Jouleon repeats both calculations until they agree. If the temperature keeps running away, there is no stable result, and Jouleon reports that.

## What is calculated

The steady junction temperature T_j of every semiconductor together with its loss at this temperature.

## How it is calculated

One device with its own path to ambient:

```
T_j = T_a + R_th,ja · P(T_j)
```

Several devices on a common heat sink, where R_sa is the resistance from the heat sink to ambient:

```
T_s = T_a + R_sa · Σ P
T_j,k = T_s + (R_jc,k + R_cs,k) · P_k(T_j,k)
```

The calculation starts at ambient temperature, evaluates the losses, calculates new temperatures and starts again. It stops when the temperatures change by less than a small tolerance.

If the iteration for a single device does not settle, for example because a loss falls steeply with the temperature, it is repeated with smaller steps. That does not change the solution. The same happens in a circuit with a resistor whose resistance changes with the temperature. For the method see [solving non-linear equations](solver-newton.md).

**Thermal runaway.** If the loss rises faster with the temperature than the heat sink can carry away, there is no stable temperature:

```
R_th · dP/dT > 1
```

Jouleon recognises this and reports it.

In the simulated modes of the desktop application the circuit is simulated again at the new temperatures, because on-resistance and forward voltage act on the currents. The Android app keeps the waveforms for the losses; only the curves in its plot are simulated again with the temperature.

## Assumptions and limits

- The result is the mean temperature in the steady state. The ripple within a period and the heating are described in [temperature over time](temperature-course.md).
- Every device has one temperature. Differences across the chip or between parallel chips do not appear.
- The thermal resistances are constant, see [thermal network](thermal-network.md).

## Sources

- A. Wintrich et al.: Application Manual Power Semiconductors, 2nd ed., SEMIKRON 2015, chapter on thermal behaviour
- Infineon AN2008-03: Thermal equivalent circuit models
