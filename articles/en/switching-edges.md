# Real switching edges and double-pulse test

> For a closer look at one edge the ideal switch is replaced by a transistor model with gate, voltage-dependent capacitances and diode recovery. The simulation then shows Miller plateau, overshoot and ringing, and the energies E_on and E_off result from it.

## What is calculated

The waveforms of a single switching edge in nanoseconds, switching energies, dv/dt, di/dt, voltage overshoot and recovery current. The double-pulse test does this for a half bridge with any gate resistance and stray inductance.

## How it is calculated

**Transistor.** In saturation the channel follows a power law, with R_DS(on) from the data sheet in the linear range:

```
I_D = k · (V_GS − V_th)^α
```

**Capacitances** come from the data sheet curves C_iss, C_oss and C_rss over the voltage. Jouleon integrates their charge, so that no charge is lost at any step length.

**Diode recovery** uses a charge model with two time constants from the data sheet values Q_rr and I_RM.

**IGBT.** The channel is the same as in the MOSFET, followed by a threshold voltage. Part of the current decays after turn-off with its own time constant (tail current).

**Energies** are the integral of voltage times current:

```
E = ∫ v_DS · i_D dt
```

Turn-on counts until the voltage has dropped, turn-off until the current has dropped. What the ringing loses afterwards is given separately.

## Assumptions and limits

- The junction temperature is constant during the edge. The recovery charge does not depend on it.
- No avalanche breakdown: a voltage above the rated one is calculated, not limited.
- The result depends strongly on the stray inductances. Without good values it shows the trend, not the exact number.

## Sources

- T. Sakurai, A. R. Newton: Alpha-power law MOSFET model, IEEE J. Solid-State Circuits 25(2), 1990
- P. O. Lauritzen, C. L. Ma: A simple diode model with reverse recovery, IEEE Trans. Power Electron. 6(2), 1991
- M. E. Hosea, L. F. Shampine: Analysis and implementation of TR-BDF2, Appl. Numer. Math. 20, 1996
