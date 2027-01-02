# Temperature over time

> Every conduction interval and every switching edge heats the chip, and the heat capacities decide how fast the temperature follows. Between two time points the thermal network is solved exactly with exponential functions.

## What is calculated

The junction temperatures, and the temperatures of resistors that heat the network, over the time of a simulation: the ripple within a switching or mains period, the heating after a start, and the heating of a network without any semiconductor.

## How it is calculated

- In every time step the mean conduction loss of the step flows into the node of the device.
- A resistor feeds R · ∫ i² dt of the step into its node.
- Every switching event adds its energy at one instant. A node with the heat capacity C rises by ΔT = E/C.

For one term of the thermal impedance and a step of the length h the temperature rise θ is:

```
θ(t + h) = θ(t) · exp(−h/τ) + R · P · (1 − exp(−h/τ))
```

A network with several nodes is split into such terms. The result is exact for a constant power during the step, whatever the step length.

On-resistance, forward voltage, switching energies and a resistance with a temperature coefficient are updated at fixed intervals with the present temperature. In a circuit in the steady state the waveforms are kept, and only the temperature that repeats after a period is calculated.

A network that contains only heat sources needs no circuit. Its heating curve is calculated directly from ambient temperature.

## Assumptions and limits

- Losses act with the temperature at the start of an update interval. The interval has to be short against the thermal time constants.
- A node without a heat capacity follows at once. Its temperature shows steps.
- The power of a drawn heat source is constant over time.

## Sources

- A. Wintrich et al.: Application Manual Power Semiconductors, 2nd ed., SEMIKRON 2015, section 5.2.2
- K. Ogata: Discrete-Time Control Systems, 2nd ed., Prentice Hall 1995, section 5-3
