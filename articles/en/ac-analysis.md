# AC analysis (Bode plot)

> One source is set to a sine of amplitude 1, all others to zero. For every frequency the linear circuit is solved with complex numbers. Magnitude and phase of a node are then the transfer function from the source to this node.

## What is calculated

Magnitude in dB and phase in degrees of the node voltages over the frequency.

## How it is calculated

Inductors and capacitors become complex impedances:

```
Z_L = j·2π·f·L        Z_C = 1 / (j·2π·f·C)
```

The same nodal equations as for the [DC operating point](dc-operating-point.md) are solved at every frequency, now with complex unknowns. Magnitude and phase of a voltage V follow from

```
magnitude = 20 · log10(|V| / 1 V)        phase = arg(V)
```

The marker at −3 dB shows the first frequency at which the magnitude crosses the value 3 dB below the largest one in the calculated range.

## Assumptions and limits

- Only linear circuits. Switches, diodes and transistors have no value without an operating point and are refused. For a switched converter see [frequency response of a converter](frequency-response.md).
- The parts are ideal: an inductor has no winding capacitance, a capacitor no series inductance, unless they are drawn.
- An ideal operational amplifier has unlimited bandwidth. Draw the pole yourself if it matters.

## Sources

- J. Vlach, K. Singhal: Computer Methods for Circuit Analysis and Design, 2nd ed., Van Nostrand Reinhold 1994, ch. 4
