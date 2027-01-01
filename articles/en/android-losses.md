# Losses and temperatures in the Android app

> The losses come from the simulated currents of the second half of the run. With a drawn thermal network the junction temperature is solved together with the losses, otherwise the temperature you set applies. Temperature coefficients and the reference point of the switching energies are fixed.

## What is calculated

Conduction, switching and recovery loss of every MOSFET, switch and diode after a transient run, and the junction temperatures.

## How it is calculated

The mean values are taken over whole switching periods in the second half of the run, so that the start does not count. The method is described in [losses from waveforms](losses-from-waveforms.md).

The Android app uses these fixed values, because its parts have only a few parameters:

```
R_DS(on)(T_j) = R_on · (1 + 0.006 · (T_j − 25 °C))
E_on(T_j) = E_on · (1 + 0.003 · (T_j − 25 °C))
E_off(T_j) = E_off · (1 + 0.002 · (T_j − 25 °C))
V_F(T_j) = V_F0 − 0.002 V/K · (T_j − 25 °C)
r_F(T_j) = r_F0 · (1 + 0.004 · (T_j − 25 °C))
E = E_ref · (I / 10 A) · (V / 48 V)
```

The energies you enter therefore belong to 10 A and 48 V. E_rec does not depend on the temperature. The body diode of a MOSFET has the resistance R_on and no recovery loss.

**Temperature.** Without thermal parts all losses are evaluated at the junction temperature you set. With a thermal network each device feeds its loss into its node, and losses and temperatures are repeated until they agree, see [junction temperature](junction-temperature.md).

A circuit of thermal parts only is calculated without any semiconductor, in the steady state or as a [heating curve](temperature-course.md).

## Assumptions and limits

- The circuit is simulated once. The waveforms are not calculated again at the new temperature, only the losses are.
- A device without a drawn path to ambient or to a fixed temperature gets 40 K/W to ambient. Draw the path to get a meaningful temperature.
- Without an ambient symbol the junction temperature you set is used as the ambient temperature of the thermal network.
- On thermal runaway the app shows a warning and the losses at ambient temperature. If the thermal network cannot be solved for another reason, the losses at the junction temperature you set are shown.
- If the circuit has not settled in the second half of the run, the losses are off. Choose a longer simulation time.
- For your own temperature coefficients and data sheet tables use the desktop application.

## Sources

- D. Graovac, M. Pürschel: IGBT Power Losses Calculation Using the Data-Sheet Parameters, Infineon application note v1.1, 2009
- Source code of the calculation: <https://github.com/jouleon/jouleon-android>
