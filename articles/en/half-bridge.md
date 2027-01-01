# Half bridge, analytic

> A phase leg with an inductor that carries power in both directions. The sign of the inductor current decides which of the two switches switches hard. Conduction losses follow from the RMS currents of both switches.

## What is calculated

Currents, losses and junction temperatures of a DC-DC half bridge that works as a buck converter (positive current) or as a boost converter (negative current).

## How it is calculated

```
D = V_out / V_dc
I_valley = I − ΔI/2        I_peak = I + ΔI/2
I_rms,HS² = D · (I² + ΔI²/12)
I_rms,LS² = (1 − D) · (I² + ΔI²/12)
```

I is the mean inductor current, positive from the switching node to the output. The duty cycle is the same for both directions.

The switching losses use the rule of the phase leg, see [switching energies](switching-energy.md):

- Buck mode with a positive valley: the upper switch turns on at I_valley and off at I_peak.
- Boost mode with a negative peak: the lower switch turns on at |I_peak| and off at |I_valley|.
- A current that changes its sign within the period splits the edges between the two switches.

All energies are scaled to V_dc. The losses are solved together with the [junction temperature](junction-temperature.md).

## Assumptions and limits

- The output is a stiff voltage, for example a battery or a DC link.
- Dead time, body diodes, reverse recovery and the charge of the output capacitances are not included.

## Sources

- R. W. Erickson, D. Maksimović: Fundamentals of Power Electronics, 3rd ed., Springer 2020, ch. 2 and app. A
