# From the schematic to the system of equations

> Kirchhoff's current law at every node and one equation for every voltage source and inductor give one system of equations for the whole circuit. Every part adds its own few entries to the matrix.

## What is calculated

The matrix A and the right-hand side b whose solution x holds all node voltages and the currents of the sources, inductors and transformer windings.

## How it is calculated

Jouleon uses the modified nodal analysis. One node is ground with 0 V. Every other node gives one equation: the currents that leave it add up to zero. A resistor between the nodes a and b contributes the current

```
i = (v_a − v_b) / R
```

and therefore four entries of ±1/R. The current of a voltage source does not follow from its voltage. It becomes a further unknown, and the source adds the equation that fixes its voltage.

**Example.** A source V_s at node 1, R_1 from node 1 to node 2, R_2 from node 2 to ground. G = 1/R, and i is the current that flows from node 1 into the source:

```
|  G_1     −G_1      1 |   | v_1 |   |  0  |     node 1
| −G_1   G_1+G_2     0 | · | v_2 | = |  0  |     node 2
|   1       0        0 |   |  i  |   | V_s |     source
```

With V_s = 10 V, R_1 = 2 Ω and R_2 = 3 Ω the solution is v_1 = 10 V, v_2 = 6 V and i = −2 A. The minus sign means that the source delivers power.

**Other parts**

- **Capacitor:** open at the DC operating point, a conductance jωC in the [Bode plot](ac-analysis.md), and a conductance with a current source in every step over time, see [integration over time](solver-integration.md).
- **Inductor and transformer winding:** their current is an unknown, like that of a voltage source. Coupled windings share their equations through the inductance matrix.
- **Switch, diode, IGBT, thyristor:** a resistance that depends on the state, with a forward voltage where the part has one, see [switches and diodes](solver-events.md).
- **Ideal operational amplifier:** its output current is an unknown, and its equation sets both input voltages equal.

The thermal network is built in the same way: temperatures take the place of voltages, and heat flows that of currents, see [thermal network](thermal-network.md).

## Assumptions and limits

- Lines between parts are ideal. A stray inductance only acts if it is drawn or entered.
- A loop of ideal voltage sources or a node without any path to ground has no unique solution. Jouleon reports it as an error.
- Large networks have a matrix that is almost empty, because every part touches only a few nodes. Only the entries that exist are stored, see [solving linear systems](solver-linear.md).

## Sources

- C. W. Ho, A. E. Ruehli, P. A. Brennan: The modified nodal approach to network analysis, IEEE Trans. Circuits Syst. 22(6), 1975
- J. Vlach, K. Singhal: Computer Methods for Circuit Analysis and Design, 2nd ed., Van Nostrand Reinhold 1994, ch. 4
