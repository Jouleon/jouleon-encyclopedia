# Three-phase inverter (B6), analytic

> With sine PWM and a sinusoidal phase current, the average and RMS currents of IGBT and diode depend only on current amplitude, modulation index and power factor. Switching losses are averaged over the half wave.

## What is calculated

Conduction and switching losses of the six IGBTs and six diodes of a three-phase two-level inverter, and their junction temperatures.

## How it is calculated

With the amplitude Î of the phase current, the modulation index m and the power factor cos φ:

```
IGBT:   I_avg = Î · (1/(2π) + m·cosφ/8)
        I_rms² = Î² · (1/8 + m·cosφ/(3π))
Diode:  I_avg = Î · (1/(2π) − m·cosφ/8)
        I_rms² = Î² · (1/8 − m·cosφ/(3π))
```

The conduction loss follows from both values, see [IGBT and diode losses](igbt-diode-losses.md). With a negative power factor (generator mode) the load moves from the IGBT to the diode.

**Switching.** A device switches only in its own half wave, at the momentary current. The mean value over the sine is

```
P_sw = f_sw · E(Î, V_dc, T_j) · k(K_i)
k(K_i) = Γ((K_i + 1)/2) / (2·√π · Γ(K_i/2 + 1))
```

For K_i = 1 this is the well-known factor k = 1/π.

## Assumptions and limits

- The switching frequency is much higher than the output frequency, and the phase current has no ripple.
- Sine modulation without third harmonic, 0 ≤ m ≤ 1. Dead time and minimum pulse widths are neglected.
- All three legs are equal. The junction temperature is the mean value; its ripple at the output frequency is not included. For that see [temperature over time](temperature-course.md).

## Sources

- D. Graovac, M. Pürschel: IGBT Power Losses Calculation Using the Data-Sheet Parameters, Infineon application note v1.1, 2009, section 4
- A. Wintrich et al.: Application Manual Power Semiconductors, 2nd ed., SEMIKRON 2015, section 3.3
