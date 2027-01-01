# Frequency response of a switched converter

> The converter is first brought into its steady state. Then a tiny sine is added to a source, a duty cycle, a phase shift or the frequency, and the reaction is calculated exactly, including the shift of every switching instant. Nothing is averaged.

## What is calculated

Gain and phase from a small disturbance to any voltage or current, the input and output impedance, and the loop gain with phase margin and gain margin.

## How it is calculated

Between two switching instants the circuit is linear, so the deviation from the steady state follows exactly from a matrix exponential. At a switching instant that moves by δt the deviation jumps:

```
w_after = w_before + (f_before − f_after) · δt
```

f is the rate of change of the state before and after the instant. A duty cycle moves the edge directly, a diode current moves the instant at which the diode stops conducting.

After one period the deviation has to repeat itself. This condition gives the deviation, and its component at the chosen frequency is the result. The influence of sampling at the switching instants is therefore included, also near half the switching frequency.

**Loop gain.** With the controller the gain around the whole loop is calculated. The phase margin is read where the magnitude crosses 1, the gain margin where the phase crosses −180°.

## Assumptions and limits

- Small signals. Near the limit between continuous and discontinuous conduction the linear range is small.
- The result shows the component at the disturbing frequency only, not the mixed products with the switching frequency.
- If two devices reach their limit at exactly the same instant for different reasons, the calculation ends with an error.

## Sources

- D. Maksimović, R. Zane: Small-Signal Discrete-Time Modeling of Digitally Controlled PWM Converters, IEEE Trans. Power Electron. 22(6), 2007
- R. I. Leine, H. Nijmeijer: Dynamics and Bifurcations of Non-Smooth Mechanical Systems, Springer 2004, ch. 7
