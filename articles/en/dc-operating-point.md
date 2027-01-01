# DC operating point

> Every capacitor is open and every inductor is a short. The remaining equations of the nodes give all voltages and currents at once.

## What is calculated

The voltages of all nodes and the currents of all branches when nothing changes any more.

## How it is calculated

Jouleon uses modified nodal analysis. At every node the sum of the currents is zero, and every voltage source and every inductor adds its own current as an unknown:

```
A · x = b        x = (node voltages, branch currents)
```

Capacitors do not appear, inductors have a voltage of zero. The system is solved directly with an LU decomposition, see [from the schematic to the system of equations](solver-equations.md) and [solving linear systems](solver-linear.md).

In a circuit with switches and diodes their states are needed first. The switches follow their gate signal at the start of the run, and every diode is on or off so that current and voltage fit: a conducting diode carries a positive current, a blocking one has less than its threshold voltage.

## Assumptions and limits

- With switches the result is the state at the time zero, with the switches as their gate signals are at that moment. It is not the mean value over a switching period. For that see [steady state](steady-state.md).
- A circuit needs a ground node, and every node needs a path for a direct current.
- An ideal operational amplifier has no supply limits.

## Sources

- C. W. Ho, A. E. Ruehli, P. A. Brennan: The modified nodal approach to network analysis, IEEE Trans. Circuits Syst. 22(6), 1975
- J. Vlach, K. Singhal: Computer Methods for Circuit Analysis and Design, 2nd ed., Van Nostrand Reinhold 1994
