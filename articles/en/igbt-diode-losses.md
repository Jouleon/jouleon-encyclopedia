# IGBT and diode losses

> The on-state is a threshold voltage plus a slope resistance, so the conduction loss needs the average and the RMS current. Switching energies E_on, E_off and E_rec are scaled from the data sheet with power laws in current and voltage.

## What is calculated

The mean conduction and switching loss of an IGBT, and the conduction and reverse-recovery loss of a diode.

## How it is calculated

```
v(i) = V_0(T_j) + r(T_j) · i
P_cond = V_0(T_j) · I_avg + r(T_j) · I_rms²
V_0(T_j) = V_0,ref + TC_V · (T_j − T_ref)
r(T_j) = r_ref · (1 + TC_r · (T_j − T_ref))
```

V_0 is the threshold voltage (V_CE0 or V_F0) and r the slope resistance (r_CE or r_F) of the output characteristic.

```
E = E_ref · (I/I_ref)^K_i · (V/V_ref)^K_v · (1 + TC_E · (T_j − T_ref,E))
P_sw = f_sw · E
```

E stands for E_on and E_off of the IGBT or for E_rec of the diode. Typical exponents are K_i ≈ 1 and K_v ≈ 1.3 to 1.4 for an IGBT, and about 0.6 for both for a diode. Each part in the library has its own values.

## Assumptions and limits

- The output characteristic is a straight line. At currents far below the fitted range the loss is too high or too low.
- The temperature coefficients hold between the data sheet temperatures, usually 25 °C and 125 to 175 °C. Outside that range the result is an extrapolation.
- The scaling holds for hard switching with an inductive load and the gate resistance of the data sheet.
- The turn-on loss of the diode is neglected.

## Sources

- D. Graovac, M. Pürschel: IGBT Power Losses Calculation Using the Data-Sheet Parameters, Infineon application note v1.1, 2009
- A. Wintrich, U. Nicolai, W. Tursky, T. Reimann: Application Manual Power Semiconductors, 2nd ed., SEMIKRON 2015, section 3.3
