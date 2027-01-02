# Load profile and lifetime

> The operating point follows a load profile over seconds to hours, and losses and temperatures are exchanged in every step. The temperature swings are then counted and turned into consumed lifetime with a power cycling model.

## What is calculated

The junction temperatures over a load profile, the energy lost, the number and size of the temperature cycles and, if wanted, the share of the lifetime that the profile uses up.

## How it is calculated

**Temperature.** In every time step the losses are calculated at the operating point of the profile and the present junction temperature, and are constant during the step. An own circuit is simulated once per operating point and again when a temperature has moved by 20 K or a temperature-dependent resistance by 2 %. The thermal network is then advanced exactly, see [temperature over time](temperature-course.md).

**Cycles.** The rainflow method splits the temperature course into full and half cycles with a swing ΔT_j and a mean temperature.

**Lifetime.** A power cycling model gives the number of cycles N_f to failure for each cycle. Two published models are available: LESIT and Bayerer (CIPS 2008). LESIT with the mean temperature T_m in kelvin:

```
N_f = A · ΔT_j^α · exp(E_a / (k_B · T_m))
```

Bayerer's model adds heating time, current per bond wire, voltage class and wire diameter.

**Sum after Miner.** Each cycle uses up a part of the lifetime:

```
D = Σ n_i / N_f,i
```

At D = 1 the lifetime is used up. The profile can therefore be repeated 1/D times.

## Assumptions and limits

- The published coefficients were fitted to certain module technologies and ranges. Cycles outside the range are extrapolated and counted in the result. For a real product use the curves of the manufacturer.
- Miner's sum does not know the order of the cycles.
- The result compares variants well. As an absolute number of years it is very uncertain.
- The ESR loss of the output capacitor is not part of the profile.

## Sources

- ASTM E1049-85: Standard Practices for Cycle Counting in Fatigue Analysis
- M. Held et al.: Fast power cycling test for IGBT modules in traction application, PEDS 1997
- R. Bayerer et al.: Model for power cycling lifetime of IGBT modules, CIPS 2008
