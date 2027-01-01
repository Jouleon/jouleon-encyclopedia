# Efficiency and power balance

> The efficiency is the delivered power divided by the input power. Only the losses that the result lists are counted. In a simulation the balance of all powers also shows how exact the run is.

## What is calculated

The efficiency η of a converter, and for a simulated circuit the balance between the power of the sources and the power turned into heat.

## How it is calculated

With the output power P_out and the sum of the calculated losses P_loss:

```
power to the output:    η = P_out / (P_out + P_loss)
power from the output:  η = (|P_out| − P_loss) / |P_out|
```

The second line applies when power flows backwards, for example in a half bridge in boost mode or an inverter in generator mode. The output is then the input.

A simulation adds up the energies of all elements over the averaging window:

```
P_sources = P_dissipated + ΔE_stored / T
```

P_dissipated is the heat in resistors, switches and diodes of the simulated circuit, ΔE_stored the change of the energy in inductors and capacitors, T the length of the window. In the steady state ΔE_stored is close to zero.

## Assumptions and limits

- The efficiency contains only what is listed: semiconductors, and inductor, capacitor and clamp where the study has them. Gate drive, control, fans and cables are not included.
- Switching losses come from data sheet energies and are added to the simulated conduction losses. They are not part of the balance of the ideal circuit.
- A balance that does not close points to time steps that are too long or a window that is not a whole number of periods.

## Sources

- R. W. Erickson, D. Maksimović: Fundamentals of Power Electronics, 3rd ed., Springer 2020, ch. 3
