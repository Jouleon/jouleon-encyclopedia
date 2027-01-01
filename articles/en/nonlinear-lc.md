# Saturating inductors and voltage-dependent capacitors

> Instead of a fixed L or C the characteristic from the data sheet is used. Jouleon integrates flux and charge, not inductance and capacitance, so volt-seconds and ampere-seconds are always right.

## What is calculated

The waveforms of a circuit with an inductor whose inductance falls with the current, or with a capacitor whose capacitance falls with the voltage.

## How it is calculated

```
v = dψ/dt        ψ = ψ(i)
i = dq/dt        q = q(v)
```

ψ is the flux linkage, q the charge. Both characteristics are tables with straight lines between the points. Inside such a piece the part behaves like a linear L or C, so that every time step is solved exactly.

Two kinds of data sheet values exist, and it matters which one you enter:

- **Incremental** inductance dψ/di: measured with a small alternating current at a bias current. Most data sheet curves are of this kind.
- **Apparent** inductance ψ/i: the value from a field calculation of the whole flux.

For ceramic capacitors the derating curve over the DC voltage is the incremental capacitance dq/dv.

## Assumptions and limits

- No hysteresis and no core loss in the waveform. Core losses are added afterwards, see [inductor losses](inductor-losses.md).
- Beyond the last point of the table the last slope goes on. Enter points up to the largest current.
- The EMC analysis uses the value at the steady state and treats the part as linear there.

## Sources

- L. O. Chua, C. A. Desoer, E. S. Kuh: Linear and Nonlinear Circuits, McGraw-Hill 1987, ch. 6
