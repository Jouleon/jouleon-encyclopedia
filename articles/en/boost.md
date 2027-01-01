# Boost converter, analytic

> Duty cycle and currents follow from the ideal boost converter, in continuous or, with a diode as rectifier, in discontinuous conduction. The low-side switch switches hard against the output voltage. A diode adds its recovery loss.

## What is calculated

Conduction mode, duty cycle, currents, losses and junction temperatures of a boost converter with a diode or a synchronous MOSFET as rectifier.

## How it is calculated

**Continuous conduction** (the inductor current never reaches zero):

```
D = 1 − V_in / V_out        I_L = I_out · V_out / V_in
I_L,rms² = I_L² + ΔI²/12
I_Q,rms = I_L,rms · √D      I_R,rms = I_L,rms · √(1 − D)
I_R,avg = I_out
```

Q is the switch, R the rectifier. Q turns on at the valley I_L − ΔI/2 and off at the peak I_L + ΔI/2, both against V_out.

**Discontinuous conduction** (only with a diode, when I_L < ΔI/2; D_c is the duty cycle from above):

```
D = D_c · √(2 · I_L / ΔI)        I_pk = √(2 · I_L · ΔI)
D_2 = D · V_in / (V_out − V_in)
I_Q,rms² = I_pk² · D / 3         I_R,rms² = I_pk² · D_2 / 3
```

The switch then turns on at zero current, and only its turn-off at I_pk counts.

A diode adds the recovery loss f_sw · E_rec at the valley current in continuous conduction. With a synchronous MOSFET the valley may become negative; then the rectifier turns off hard and the switch turns on at zero voltage. See [switching energies](switching-energy.md) and [junction temperature](junction-temperature.md).

## Assumptions and limits

- Ideal switches for the currents, constant input and output voltage.
- The charge of the output capacitances and the conduction in the dead time are not included.

## Sources

- R. W. Erickson, D. Maksimović: Fundamentals of Power Electronics, 3rd ed., Springer 2020, ch. 2 and 5
