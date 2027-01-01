# Phase-shifted full bridge, analytic

> The primary current is calculated piece by piece for commutation, power transfer and freewheeling, including the duty cycle that the leakage inductance costs. An energy balance decides whether the two legs turn on at zero voltage.

## What is calculated

Duty cycle, duty-cycle loss, currents, zero-voltage switching, losses and junction temperatures of an isolated full bridge with phase shift and output inductor.

## How it is calculated

Each half period T_h = 1/(2 · f_sw) has three parts:

- **Commutation:** the input voltage reverses the primary current through the leakage L_lk. The secondary is shorted meanwhile, and no power is transferred.
- **Power transfer:** the inductor current rises from the valley to the peak.
- **Freewheeling:** the primary is shorted and the inductor current falls.

Jouleon solves the three parts exactly. Without ripple this gives the known loss of duty cycle:

```
ΔD = 4 · L_lk · f_sw · I_out / (n · V_in)        D_eff = D − ΔD
```

**Zero-voltage switching.** The energy in the inductance has to recharge both output capacitances of a leg:

```
½ · L · I² ≥ C_oss · V_in²
```

The leading leg has the reflected output inductor to help and nearly always reaches this. The lagging leg has only L_lk. If the energy is too small, the switch turns on at the remaining voltage V_r and loses C_oss · V_r².

Every turn-off is hard, at I_peak/n in the leading and at the freewheeling current in the lagging leg. Rectifier diodes add their recovery energy. See [switching energies](switching-energy.md) and [junction temperature](junction-temperature.md).

## Assumptions and limits

- No magnetizing current. In reality it helps the lagging leg to switch at zero voltage.
- No dead time, no ringing of the rectifier, no loss of the transformer.
- The output inductor stays in continuous conduction.

## Sources

- J. A. Sabaté et al.: Design considerations for high-voltage high-power full-bridge zero-voltage-switched PWM converter, IEEE APEC 1990, pp. 275–284
- R. W. Erickson, D. Maksimović: Fundamentals of Power Electronics, 3rd ed., Springer 2020, ch. 6
