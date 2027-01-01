# Dual active bridge, analytic

> Two full bridges work with 50 % duty cycle on a series inductance. The phase shift between them sets the power. The inductor current is piecewise linear, and its value at each edge decides whether the bridge switches hard or at zero voltage.

## What is calculated

Power, currents, zero-voltage switching, losses and junction temperatures of a dual active bridge with single phase shift, for both directions of power.

## How it is calculated

With the phase shift φ in radians, the turns ratio n and the series inductance L on the primary side:

```
P = n · V_1 · V_2 · φ · (π − |φ|) / (2 · π² · f_sw · L)
I_0 = (n · V_2 · (1 − 2·|φ|/π) − V_1) / (4 · f_sw · L)
I_φ = (V_1 · (2·|φ|/π − 1) + n · V_2) / (4 · f_sw · L)
```

I_0 and I_φ are the inductor currents at the edges of the primary and the secondary bridge. Between them the current is a straight line, which gives the RMS value exactly. Every switch carries its winding current for half a period, so its RMS current is that of the winding divided by √2.

**Switching.** The primary bridge switches at −I_0, the secondary bridge at n · I_φ. A positive value means turn-on at zero voltage and a hard turn-off at this current. A negative value means a hard turn-on. With d = n · V_2/V_1 the limits are:

```
primary:    |φ| ≥ π/2 · (1 − 1/d)
secondary:  |φ| ≥ π/2 · (1 − d)
```

The losses are solved together with the [junction temperature](junction-temperature.md).

## Assumptions and limits

- No dead time, no magnetizing current, no loss in the transformer.
- Zero voltage means here that the current has the right sign. Whether its energy is enough to recharge the output capacitances is not checked.

## Sources

- M. N. Kheraluwala et al.: Performance characterization of a high-power dual active bridge DC-to-DC converter, IEEE Trans. Ind. Appl. 28(6), 1992
- F. Krismer: Modeling and Optimization of Bidirectional Dual Active Bridge DC–DC Converter Topologies, Diss. ETH Zürich 19177, 2010, ch. 2
