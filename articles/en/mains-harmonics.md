# Mains harmonics

> The calculated mains current is split into its harmonics up to order 40 and compared with the tables of IEC 61000-3-2 or IEC 61000-3-12. The comparison shows margins and does not say whether a device meets the standard.

## What is calculated

The harmonic currents of a device at the mains, their limits and margins, and distortion, power and power factor of the input.

## How it is calculated

The harmonics come from whole mains periods of the run, as described in [spectrum, distortion and power](spectrum-power.md). The limit for each order depends on the class:

- Class A and B: fixed values in ampere.
- Class C (lighting): relative to the fundamental current.
- Class D: in ampere per watt of active power.
- IEC 61000-3-12 (16 to 75 A): relative to a reference current, depending on the short-circuit power of the connection. Between two rows of the table the value is interpolated.

```
R_sce = S_sc / S_equ
```

R_sce is the short-circuit ratio of the connection: short-circuit power divided by rated power of the device.

## Assumptions and limits

- The run must be settled and the mains voltage a clean sine. Notes appear if this is not so.
- You choose the class. Whether it is the right one for the device is for the standard to say.
- The averaging of the measurement after IEC 61000-4-7 is not part of the calculation.
- No result says that the standard is met.

## Sources

- IEC 61000-3-2, IEC 61000-3-12, IEC 61000-4-7
- IEEE Std 1459-2010
