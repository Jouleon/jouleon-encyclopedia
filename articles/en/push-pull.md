# Push-pull converter, analytic

> Two primary switches work in alternation on a centre-tapped transformer, and the output inductor sees twice the switching frequency. Turn-on is against the input voltage, turn-off against twice the input voltage. The leakage inductance lowers the turn-on energy.

## What is calculated

Duty cycle, currents, semiconductor losses, clamp loss of the leakage energy and junction temperatures of a push-pull converter in continuous conduction.

## How it is calculated

With the turns ratio n = N_p/N_s of one primary half to one secondary half:

```
D = n · V_out / (2 · V_in)          (D < 0.5 per switch)
I_rms,S² = D · (I_out² + ΔI²/12) / n²
I_avg,R = I_out / 2
I_rms,R² = (I_out² + ΔI²/12) · (D + (0.5 − D)/2)
```

S is a switch, R a rectifier. While both switches are off, the two rectifiers share the inductor current.

**Switching.** A switch turns on at I_valley/n against V_in and off at I_peak/n. The turn-off energy is scaled to 2 · V_in, because the leakage drives the drain above V_in. The load current reaches the switch through the leakage inductance, which lowers E_on, see [switching energies](switching-energy.md). A rectifier turns off at half the valley current against 2 · V_in/n.

**Clamp.** The energy of the leakage inductance goes into the clamp at every turn-off.

The losses are solved together with the [junction temperature](junction-temperature.md).

## Assumptions and limits

- Ideal transformer: no magnetizing current, and leakage only in the turn-on energy and the clamp loss.
- The current of the output inductor must not reach zero.
- The factor for the leakage inductance is an estimate.

## Sources

- R. W. Erickson, D. Maksimović: Fundamentals of Power Electronics, 3rd ed., Springer 2020, ch. 6
