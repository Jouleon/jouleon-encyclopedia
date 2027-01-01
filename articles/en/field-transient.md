# Magnetic field over time

> The magnetic field with its eddy currents is calculated step by step over time, together with the source or circuit that drives it. This shows how current and field penetrate a conductor after a step or a pulse.

## What is calculated

Current, voltage, losses and field of conductors and coils over time, for any waveform and also with a B-H curve.

## How it is calculated

In a conductor the changing field induces a voltage that opposes the current:

```
−div(ν · grad A) + σ · ∂A/∂t = σ · u(t)
```

The time derivative is replaced by the difference to the last step (backward Euler) with the step h:

```
∂A/∂t ≈ (A_new − A_old) / h
```

In every step the field and the connected source are solved together, so that the current in the conductors and the current in the source are the same. With a B-H curve this is repeated in every step until the permeability fits the field.

## Assumptions and limits

- The method is stable for every step but only of first order: a step that is too long damps and delays fast changes. Halve the step to check.
- The field starts at zero.
- Windings with many thin turns carry a uniform current density, without eddy currents.
- No hysteresis.
- See also [the method](field-method.md) for mesh and boundary.

## Sources

- J. Jin: The Finite Element Method in Electromagnetics, 3rd ed., Wiley 2014, ch. 9
- P. Dular et al.: IEEE Trans. Magn. 34(5), 1998 (coupling of circuits with solid and stranded conductors)
