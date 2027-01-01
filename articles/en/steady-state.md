# Steady state: switching and shooting

> In the steady state every period looks like the one before. Jouleon finds it either by simulating period after period until nothing changes, or with Newton's method, which looks for the matching initial state directly.

## What is calculated

One period of all voltages and currents in the settled state of a converter, and from it the [losses from waveforms](losses-from-waveforms.md).

## How it is calculated

The state x holds all capacitor voltages and inductor currents. Simulating one period turns the state x_0 at its start into the state Φ(x_0) at its end. In the steady state both are equal:

```
Φ(x_0) = x_0
```

**Switching** (mode 2): one period after the other is simulated until the change is below the tolerance and the losses are constant. Circuits with little damping need many periods.

**Shooting** (mode 3): Newton's method calculates a better initial state from the difference. The matrix M says how the end of the period reacts to the start:

```
(M − 1) · Δx = −(Φ(x_0) − x_0)        x_0 → x_0 + Δx
```

M follows from the circuit between the switching instants. A few periods are usually enough, whatever the damping. If a step leads nowhere, Jouleon takes smaller steps or simulates some periods in between. For the method see [solving non-linear equations](solver-newton.md).

With a thermal setup the circuit is solved again at every new [junction temperature](junction-temperature.md).

## Assumptions and limits

- All gate signals and sources must repeat with the same period. A closed control loop has no such solution and is calculated as a [transient](transient.md).
- The [transient](transient.md) underneath works with ideal switches.
- The result is one steady state. It does not say how the circuit gets there or whether a controller keeps it stable.

## Sources

- T. J. Aprille, T. N. Trick: Steady-state analysis of nonlinear circuits with periodic inputs, Proc. IEEE 60(1), 1972
- K. S. Kundert, J. K. White, A. Sangiovanni-Vincentelli: Steady-State Methods for Simulating Analog and Microwave Circuits, Kluwer 1990, ch. 5
