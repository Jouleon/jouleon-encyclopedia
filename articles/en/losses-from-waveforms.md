# Losses from simulated waveforms

> The circuit is simulated with ideal switches. The data sheet models are then evaluated on the simulated currents: conduction as an integral over time, switching as one energy per switching event in the averaging window.

## What is calculated

Conduction, switching and recovery loss of every semiconductor in a simulated circuit, as mean values over a window of whole periods.

## How it is calculated

**Conduction** over the time in which the device carries current, with the window from t_a to t_b and T = t_b − t_a:

```
P_cond = (V_0(T_j) · ∫ i dt + r(T_j) · ∫ i² dt) / T
```

For a MOSFET V_0 is zero and r is R_DS(on). The current is linear between two calculated points, so the integrals are exact.

**Switching.** The simulation lists every switching event with its current and voltage. Each one adds an energy:

```
P_sw = (Σ E_on + Σ E_off + Σ E_rec) / T
```

The energies are scaled from the data sheet, see [switching energies](switching-energy.md). A turn-on while the antiparallel diode conducts happens at zero voltage and costs nothing. If C_oss is given, the charge that the diode carried in the dead time shows whether the node would have swung completely.

With a thermal network the on-state values follow the junction temperature. The desktop application simulates the circuit again until both agree, the Android app evaluates the losses again on the same waveforms, see [junction temperature](junction-temperature.md).

## Assumptions and limits

- Ideal switches: an edge has no duration, and dv/dt, overshoot and ringing do not appear.
- The switching energy is added afterwards and does not act back on the waveforms.
- The window has to contain whole periods of a settled circuit, otherwise the mean value is off.

## Sources

- D. Graovac, M. Pürschel: IGBT Power Losses Calculation Using the Data-Sheet Parameters, Infineon application note v1.1, 2009, section 2
- A. Wintrich et al.: Application Manual Power Semiconductors, 2nd ed., SEMIKRON 2015, section 3.3
