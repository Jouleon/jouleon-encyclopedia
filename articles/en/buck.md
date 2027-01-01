# Buck converter, analytic

> Duty cycle and inductor ripple follow from the volt-second balance of an ideal synchronous buck. From them come the RMS currents of both switches, the conduction losses and the switching losses at the peak and the valley of the inductor current.

## What is calculated

Duty cycle, currents, losses and junction temperatures of a synchronous buck converter in continuous conduction.

## How it is calculated

```
D = V_out / V_in
ΔI = V_out · (1 − D) / (L · f_sw)
I_valley = I_out − ΔI/2        I_peak = I_out + ΔI/2
I_rms,HS² = D · (I_out² + ΔI²/12)
I_rms,LS² = (1 − D) · (I_out² + ΔI²/12)
```

HS is the high-side, LS the low-side switch. The conduction loss follows from the RMS current, see [MOSFET losses](mosfet-losses.md).

With a positive valley current only the high-side switch switches hard: it turns on at I_valley and off at I_peak, both against V_in. If the ripple is so large that the valley is negative, the low-side switch turns off hard instead and the high-side one turns on at zero voltage, see [switching energies](switching-energy.md).

The losses are then solved together with the [junction temperature](junction-temperature.md). Losses of the inductor and the output capacitor are calculated separately, see [inductor losses](inductor-losses.md) and [output capacitor](output-capacitor.md).

## Assumptions and limits

- Ideal switches for the currents: voltage drops do not change the duty cycle.
- Both switches are driven in alternation, so the current may become negative. There is no discontinuous mode.
- Dead time, body-diode conduction and the charge of the output capacitances are not included.
- For these effects use the simulated modes, see [steady state](steady-state.md).

## Sources

- R. W. Erickson, D. Maksimović: Fundamentals of Power Electronics, 3rd ed., Springer 2020, ch. 2 and app. A
