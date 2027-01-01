# Thyristor rectifiers and firing angle

> A thyristor is simulated like a diode that needs a gate pulse to turn on. It turns off when its current ends. The firing angle counts from the instant at which a diode would start to conduct.

## What is calculated

The waveforms of line-commutated converters, the mean output voltage for a firing angle, and whether the time between turn-off and returning forward voltage is long enough.

## How it is calculated

The thyristor turns on when a gate pulse meets a forward voltage. It stays on without a pulse until its current reaches zero.

With a smooth, continuous direct current I_d the mean output voltages are:

```
single-phase bridge:  V_d = (2·V̂/π) · cos α − (2/π)·ω·L_s·I_d
three-phase bridge:   V_d = (3·V̂_LL/π) · cos α − (3/π)·ω·L_s·I_d
```

V̂ is the peak value of the mains voltage, V̂_LL that between two lines, L_s the inductance of the mains. The second term is the loss of voltage during commutation. The simulation does not use these formulas; they are a good check.

**Turn-off time.** After the current zero the thyristor needs the time t_q from the data sheet before it can block again. Jouleon compares it with the time that the circuit gives.

## Assumptions and limits

- A turn-off time that is too short is reported. The simulated thyristor does not turn on again by itself because of it.
- No limits for di/dt and dv/dt, no gate current.
- In a three-phase bridge the pulses should be longer than 60°, so that two thyristors can start together.

## Sources

- N. Mohan, T. M. Undeland, W. P. Robbins: Power Electronics, 3rd ed., Wiley 2003, ch. 6
