# Transient: waveforms over time

> The circuit equations are integrated in small steps whose length follows the error. Every switching instant and every zero crossing of a diode current is hit exactly, because the circuit changes there.

## What is calculated

All node voltages and branch currents over time, from the start to the chosen end.

## How it is calculated

Between two switching instants the circuit is linear. Inductors and capacitors are integrated with the trapezoidal rule, here for a capacitor with the step h:

```
v(t+h) = v(t) + h/(2·C) · (i(t) + i(t+h))
```

**Step length.** After every step the error is estimated from the last points. If it is too large, the step is repeated with a shorter length. If it is small, the next step becomes longer. More about this: [integration over time](solver-integration.md).

**Switches and diodes.** A gate edge is always a time point. A diode turns off where its current crosses zero and on where its voltage reaches the threshold. This instant is searched for within the step, and the calculation continues from there with the new circuit. The currents of the inductors and the voltages of the capacitors stay the same at that moment. More about this: [switches and diodes](solver-events.md).

**Circuits without switches** are integrated with a method of fourth order (SDIRK4) where the error sets the step length.

## Assumptions and limits

- Switches are ideal: they have a resistance when on and a very high one when off, and change at once. Overshoot and ringing of an edge do not appear, see [real switching edges](switching-edges.md).
- The start counts. Without a set initial value the run begins at rest or at the DC operating point, and the circuit needs time to settle. For the settled state see [steady state](steady-state.md).
- The tolerance limits the error of one step. Over long runs small errors add up; a smaller largest step helps.

## Sources

- J. Vlach, K. Singhal: Computer Methods for Circuit Analysis and Design, 2nd ed., Van Nostrand Reinhold 1994, ch. 13
- E. Hairer, G. Wanner: Solving Ordinary Differential Equations II, 2nd ed., Springer 1996
