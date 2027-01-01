# MOSFET losses

> Conduction loss is the squared RMS current times the on-resistance at the junction temperature. Switching loss scales the data sheet energies E_on and E_off with current, voltage and switching frequency.

## What is calculated

The mean conduction and switching loss of a MOSFET (silicon, SiC or GaN) in watts.

## How it is calculated

```
R_DS(on)(T_j) = R_25 · (1 + TC · (T_j − 25 °C))
P_cond = I_rms² · R_DS(on)(T_j)
```

The coefficient TC is the slope of the resistance over the temperature, for example 0.006 1/K for +0.6 % per kelvin.

```
E_on(T_j) = E_on,ref · (1 + TC_on · (T_j − 25 °C))
P_sw = f_sw · (E_on · I_on + E_off · I_off) / I_ref · V / V_ref
```

E_off has its own temperature coefficient in the same way. I_ref and V_ref are the test point of the data sheet, I_on and I_off the currents at the two edges, V the voltage that the switch commutates. Whether an edge counts at all is decided by the rule for hard and soft switching, see [switching energies](switching-energy.md).

The RMS current comes from the formulas of the converter or from the simulated waveform, see [losses from waveforms](losses-from-waveforms.md).

## Assumptions and limits

- The resistance is linear in the temperature. Far outside the range of the data sheet this is an extrapolation.
- The energies are linear in current and voltage. E_off at small currents and the charge of the output capacitance follow this only roughly.
- The energies belong to the gate resistance and gate voltage of the data sheet test. Another gate resistance changes them, see [real switching edges](switching-edges.md).
- Gate drive loss is not included.

## Sources

- R. W. Erickson, D. Maksimović: Fundamentals of Power Electronics, 3rd ed., Springer 2020
- D. Graovac, M. Pürschel: IGBT Power Losses Calculation Using the Data-Sheet Parameters, Infineon application note v1.1, 2009 (linear scaling of the energies)
