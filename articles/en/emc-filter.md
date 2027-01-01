# EMC filter: design and insertion loss

> From the disturbance without a filter and the limit line follows the missing attenuation, and from it the corner frequency of an LC filter. This gives start values for choke and capacitors. Only the calculation with the filter in the circuit shows the real effect.

## What is calculated

Start values for the common-mode choke, the X and Y capacitors and the differential-mode inductor, the insertion loss of a filter and its output impedance.

## How it is calculated

**Missing attenuation.** Common mode and differential mode may add up in one line, so each has to stay 6 dB below the limit, plus a reserve.

**Corner frequency.** A filter with n stages attenuates by 40 · n dB per decade above its corner frequency f_c. The line with this slope that just covers the needed attenuation gives f_c.

**Parts:**

```
common mode:        L_cm · 2 · C_y = 1 / (2π · f_c,cm)²
differential mode:  L_dm · C_x = 1 / (2π · f_c,dm)²
```

C_y is limited by the leakage current at the mains frequency. The leakage inductance of the choke counts for the differential mode.

**Choke.** Its permeability falls with the frequency and gets a lossy part. Jouleon uses the curves µ' and µ'' of the chosen material; the built-in ones are illustrative examples:

```
Z = ω · L · (µ'' + j·µ') / µ_i
```

**Insertion loss** is the voltage at the load without the filter divided by that with it, in dB, for a given source and load impedance.

**Stability.** A converter with constant power behaves like a negative resistance. The output impedance of the filter should stay below V²/P.

**Trade-off.** Slow edges disturb less but lose more. The comparison over gate resistance and switching frequency calculates every point completely.

## Assumptions and limits

- The start values know no parasitics and no saturation of the choke.
- Curves with 50 Ω on both sides are good for a comparison with data sheets. A real converter has other impedances.
- A capacitor without a series inductance filters in the calculation at frequencies at which a real one no longer does.

## Sources

- F.-Y. Shih, D. Y. Chen, Y.-P. Wu, Y.-T. Chen: A procedure for designing EMI filters for AC line applications, IEEE Trans. Power Electron. 11(1), 1996
- R. D. Middlebrook: Input filter considerations in design and application of switching regulators, IEEE IAS Annual Meeting 1976
- E. C. Snelling: Soft Ferrites, 2nd ed., Butterworths 1988
