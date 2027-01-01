# Spectrum, distortion and power

> The calculated waveform is split into its harmonics over whole periods of the fundamental. From the harmonics follow the distortion THD, from voltage and current the active, reactive and apparent power and the power factor.

## What is calculated

The RMS value of every harmonic of a signal, the total harmonic distortion, and the power figures of a pair of voltage and current.

## How it is calculated

The Fourier series is calculated exactly for the straight pieces between the time points. With Y_h as the RMS value of the harmonic of order h:

```
THD_F = √(Σ Y_h²) / Y_1        (h from 2)
THD_R = √(Σ Y_h²) / Y_rms
```

THD_F refers to the fundamental, THD_R to the RMS value of the whole signal.

```
P = mean of v · i              active power
S = V_rms · I_rms              apparent power
Q_1 = V_1 · I_1 · sin φ_1      fundamental reactive power
λ = P / S                      power factor
```

λ contains distortion and phase shift, cos φ_1 only the phase shift of the fundamental.

For three phases P, Q_1 and S are the sums over the phases.

For the limits at the mains see [mains harmonics](mains-harmonics.md).

## Assumptions and limits

- The fundamental frequency must be right and the signal settled. Otherwise one line spreads over its neighbours.
- The highest order limits the THD. At the mains the order 40 is usual.
- The time points of the run limit the highest meaningful frequency.

## Sources

- IEEE Std 1459-2010, section 3.1.2
- IEC 61000-4-7: harmonics and interharmonics measurement
