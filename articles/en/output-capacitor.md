# Output capacitor: ripple and loss

> The capacitor carries the alternating part of the current that feeds the output. Its RMS value times the series resistance gives the loss, the charge per period gives the voltage ripple.

## What is calculated

RMS current, loss in the series resistance (ESR) and voltage ripple of the output capacitor, and the capacitance for a wanted ripple.

## How it is calculated

```
buck:                     I_C,rms = ΔI / √12
push-pull, full bridge:   I_C,rms = ΔI / √12       (without leakage)
boost, flyback:           I_C,rms = √(I_R,rms² − I_out²)
P_C = I_C,rms² · ESR
```

I_R is the current of the rectifier. In a simulated mode the RMS value comes from the calculated waveform.

The voltage ripple follows from the charge that flows in and out within a period. For the simple cases this is:

```
buck:                     ΔV = ΔI / (8 · f_sw · C)
push-pull, full bridge:   ΔV = ΔI / (16 · f_sw · C)
boost, flyback:           ΔV = I_out · D / (f_sw · C)
```

The last line holds in continuous conduction while the rectifier current does not fall below I_out (flyback: without leakage).

Jouleon calculates the charge from the exact current shape. It therefore also covers discontinuous conduction and the leakage inductance of the full bridge.

## Assumptions and limits

- The load current is constant, so the whole ripple flows through the capacitor.
- The simple formulas are for an ideal capacitor. The inductance of the capacitor is not included.
- The ESR is one constant value. In electrolytic capacitors it depends strongly on temperature and frequency.
- The loss has no thermal model and no temperature.

## Sources

- R. W. Erickson, D. Maksimović: Fundamentals of Power Electronics, 3rd ed., Springer 2020, ch. 2 and app. A
