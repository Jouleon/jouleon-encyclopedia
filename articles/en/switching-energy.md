# Switching energies: when and how much

> The sign of the current at an edge decides whether a switch turns on hard or at zero voltage. Hard edges count with the data sheet energy, scaled to the current and voltage of the edge. Leakage inductance and the kind of freewheeling diode change the turn-on energy.

## What is calculated

Which edges of a phase leg cause switching loss, and the energy of each of these edges.

## How it is calculated

**Hard or soft.** The current is positive when it flows out of the switching node. At the end of the on-time of the upper switch it is I_peak, at the end of the on-time of the lower switch I_valley:

- I_peak > 0: the upper switch turns off hard, the lower one turns on at zero voltage.
- I_peak < 0: the lower switch turns on hard.
- I_valley > 0: the upper switch turns on hard.
- I_valley < 0: the lower switch turns off hard, the upper one turns on at zero voltage.

**Energy.** The data sheet energy is scaled as described for the [MOSFET](mosfet-losses.md) and for [IGBT and diode](igbt-diode-losses.md).

**Freewheeling device.** E_on of a data sheet is measured with a certain diode. With a body diode it contains the recovery current, with a Schottky diode or a GaN transistor it does not. If the part has both values, Jouleon takes the one that fits the circuit. If not, the known value counts unchanged and a note says in which direction the result is off.

**Leakage inductance.** An inductance L in the commutation loop takes over part of the voltage while the current rises. The flyback and push-pull use

```
E_on(L) = E_on / (1 + L / L_c)        L_c = V / (di/dt)
```

with the di/dt estimated from the data sheet energy.

**Output capacitance.** If the dead time or the current is too small to swing the node completely, the switch turns on at the remaining voltage V_r and loses C_oss · V_r² for the two capacitances of the leg. This counts only where C_oss is given.

## Assumptions and limits

- The energies are those of the data sheet test, with its gate resistance and stray inductance.
- The leakage factor is an estimate. Against a simulation of the edges it was within 0.12 of the ratio at the matching gate resistance, and up to 0.3 too high for faster edges.
- C_oss is a constant, energy or charge equivalent value.

## Sources

- R. W. Erickson, D. Maksimović: Fundamentals of Power Electronics, 3rd ed., Springer 2020, chapters on switch realization and soft switching
- A. Wintrich et al.: Application Manual Power Semiconductors, 2nd ed., SEMIKRON 2015, section 3.3
- B. J. Baliga: Fundamentals of Power Semiconductor Devices, 2nd ed., Springer, ch. 6
