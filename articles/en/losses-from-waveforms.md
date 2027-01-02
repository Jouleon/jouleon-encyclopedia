# Losses from simulated waveforms

> The circuit is simulated with ideal switches. The data sheet models are then evaluated on the simulated currents: conduction as an integral over time, switching as one energy per switching event in the averaging window.

## What is calculated

Conduction, switching and recovery loss of every semiconductor in a simulated circuit, and the loss of every resistor that heats a thermal network, as mean values over a window of whole periods.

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

**Resistor.** All its electrical power becomes heat:

```
P = R(T) · ∫ i² dt / T_window
R(T) = R_ref · (1 + α · (T − T_ref))
```

The temperature coefficient α is zero unless you enter it in the desktop application, and the resistance is then constant.

With a thermal network the on-state values follow the junction temperature. The desktop application simulates the circuit again until both agree, the Android app evaluates the losses again on the same waveforms, see [junction temperature](junction-temperature.md).

## Assumptions and limits

- Ideal switches: an edge has no duration, and dv/dt, overshoot and ringing do not appear.
- The switching energy is added afterwards and does not act back on the waveforms.
- A step or pulse source jumps between two calculated points. The loss of a resistor directly at such a source is therefore off by up to one time step per jump.
- R(T) is a straight line. With a current source and a large positive α the temperature can run away, and Jouleon reports that.
- The window has to contain whole periods of a settled circuit, otherwise the mean value is off.

## Sources

- D. Graovac, M. Pürschel: IGBT Power Losses Calculation Using the Data-Sheet Parameters, Infineon application note v1.1, 2009, section 2
- A. Wintrich et al.: Application Manual Power Semiconductors, 2nd ed., SEMIKRON 2015, section 3.3
- IEC 60115-1: Fixed resistors for use in electronic equipment, temperature coefficient of resistance
