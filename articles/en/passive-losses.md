# Losses of passive parts in your own circuit

> A drawn inductor or capacitor is ideal. With additional data for core, winding or series resistance its loss is calculated afterwards from the simulated current, together with the temperature of the part.

## What is calculated

Losses and temperatures of inductors, common-mode chokes and capacitors of an own circuit, for example of an EMC filter.

## How it is calculated

- **Inductor:** core and winding loss from the simulated current, see [inductor losses](inductor-losses.md).
- **Common-mode choke:** copper loss of both windings, and core loss from the common-mode current with the imaginary part of the permeability.
- **Capacitor:** loss in the series resistance from the RMS current.

```
P_C = I_rms² · ESR
```

With a thermal resistance the temperature is solved along with the loss.

If a part of the loss is already contained in the simulated circuit, for example in the drawn winding resistance of a choke, it counts only once in the [power balance](efficiency.md).

## Assumptions and limits

- The losses do not act back on the waveforms.
- The ESR is a constant value. In electrolytic capacitors it depends on temperature and frequency.
- The permeability data of a choke hold for small flux densities.

## Sources

- K. Venkatachalam et al.: Accurate prediction of ferrite core loss with nonsinusoidal waveforms using only Steinmetz parameters, IEEE COMPEL 2002
- E. C. Snelling: Soft Ferrites, 2nd ed., Butterworths 1988
