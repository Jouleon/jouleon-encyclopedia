# Radiated emission (30 MHz to 300 MHz)

> The field strength at the antenna is estimated from the common-mode current of a cable and the current in a loop. What is not known, such as the far end of the cable or the ground plane, is calculated as a band from the lowest to the highest case.

## What is calculated

The field strength in dBµV/m at 1, 3 or 10 m distance for a given current, and the current at which the field would reach a limit line.

## How it is calculated

**Cable.** The cable is divided into short pieces. Each one radiates like a small current element, with all three parts of its field, which fall with 1/r, 1/r² and 1/r³. At 1 m the usual far-field formula would be wrong by several dB.

**Loop.** A small current loop is calculated in the same way as a magnetic dipole. Far away its field grows with area, current and the square of the frequency:

```
E ∝ A · I · f² / r
```

**Band.** The far end of the cable can be open, closed or unknown, and the ground plane present or missing. All cases are calculated, and the lowest and the highest are shown.

**Current.** It comes from a measurement with a current probe or from the circuit with real edges, with the supply cable as a line above a plane.

## Assumptions and limits

- The current is the total common-mode current of the cable. The current of a single conductor is another value.
- Housing, shields, heat sinks and other cables are missing. The result is an estimate and no upper limit.
- A result must not be converted from one distance to another. Calculate again with the other distance.
- No result says that a limit is met.

## Sources

- C. R. Paul: Introduction to Electromagnetic Compatibility, 2nd ed., Wiley 2006
- C. R. Paul: Analysis of Multiconductor Transmission Lines, 2nd ed., Wiley 2008, section 4.2
