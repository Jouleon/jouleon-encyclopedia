# Flyback converter, analytic

> The magnetizing current is calculated exactly for the ideal circuit with leakage inductance and clamp, in continuous and discontinuous conduction. From it come the losses of the switch and the rectifier and the energy that the clamp takes at every turn-off.

## What is calculated

Conduction mode, duty cycle, currents, semiconductor losses, clamp loss and junction temperatures of a flyback converter with an RCD clamp.

## How it is calculated

With the turns ratio n = N_p/N_s, the magnetizing inductance L_m, the leakage L_lk, the reflected voltage V_r = n · V_out, k = L_m/(L_m + L_lk) and the period T:

```
D_eff = V_r / (k · V_in + V_r)
ΔI = V_in · D_eff · T / (L_m + L_lk)
```

These are the values for continuous conduction. The mean magnetizing current follows from the charge balance of the output. In discontinuous conduction the magnetizing energy of the peak current leaves the core completely in every period, to the output and in part to the clamp.

**Clamp.** At every turn-off the energy in the leakage flows into the clamp together with a part of the magnetizing energy:

```
E_cl = ½ · L_lk · I_pk² · V_cl / (V_cl − V_r)
P_cl = f_sw · E_cl
```

**Switch.** Conduction from the exact RMS current. It turns off at I_pk against V_in + V_cl. In continuous conduction it turns on at the valley current, and the leakage lowers E_on, see [switching energies](switching-energy.md). The energy ½ · C_oss · V² of the output capacitance is added as far as E_off does not already contain it.

**Rectifier.** Forward loss from the average current I_out and the RMS current of the secondary. In continuous conduction the recovery energy is added.

## Assumptions and limits

- Constant input, output and clamp voltage.
- E_on with leakage is an estimate. E_rec belongs to the di/dt of the data sheet.
- In discontinuous conduction the switch is assumed to turn on at V_in. Turning on in a valley of the ringing loses less.
- Losses of the transformer are not included.

## Sources

- R. W. Erickson, D. Maksimović: Fundamentals of Power Electronics, 3rd ed., Springer 2020, ch. 5 and 6
