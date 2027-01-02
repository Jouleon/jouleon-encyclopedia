# Losses and temperatures in the Android app

> The losses come from the simulated currents of the second half of the run. With a drawn thermal network the junction temperature is solved together with the losses, otherwise the temperature you set applies. Temperature coefficients and the reference point of the switching energies are fixed.

## What is calculated

Conduction, switching and recovery loss of every MOSFET, switch and diode after a transient run, the loss of every resistor that heats a thermal network, and the temperatures.

## How it is calculated

The mean values are taken over whole switching periods in the second half of the run, so that the start does not count. If nothing switches, the period of the sine or pulse source counts; if it does not fit into the second half, the mean of the second half is taken. The method is described in [losses from waveforms](losses-from-waveforms.md).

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

**Resistor.** The symbol for the losses of a part also takes a resistor. It feeds R · i² into its node, with a constant R. Its loss has a row of its own and does not count in the sum of the semiconductor losses.

**Temperature.** Without thermal parts all losses are evaluated at the junction temperature you set. With a thermal network each device feeds its loss into its node, and losses and temperatures are repeated until they agree, see [junction temperature](junction-temperature.md).

**Temperatures in the plot.** With a thermal network the circuit is then simulated a second time, now with the [temperature over time](temperature-course.md). It starts at the temperatures of the steady state, because a heat sink needs minutes and the run lasts milliseconds. Voltages and currents in the plot come from this second run. "Heating" in the plot shows the way from ambient temperature to the steady state with constant mean losses, over five times the sum of the thermal time constants.

A circuit of thermal parts only is calculated without any semiconductor, in the steady state or as a [heating curve](temperature-course.md).

## Assumptions and limits

- The losses come from the first run with the on-state values you enter. The second run updates on-resistance and forward voltage once per switching period, in long runs less often (at most 2000 times), and 200 times per run if nothing switches; the losses are not calculated again from it.
- A junction without a heat capacity follows the start-up current at once and can look far hotter in the plot than in the steady state. If it leaves the range of the device model, the plot has no temperatures for the run and says so; voltages and currents then come from the first run. A heat capacity at the junction helps.
- The heating curve keeps the losses of the steady state from the start. In reality they change with the temperature.
- A device without a drawn path to ambient or to a fixed temperature gets 40 K/W to ambient. Draw the path to get a meaningful temperature.
- Without an ambient symbol the junction temperature you set is used as the ambient temperature of the thermal network.
- On thermal runaway the app shows a warning and the losses at ambient temperature. If the thermal network cannot be solved for another reason, the losses at the junction temperature you set are shown.
- If the circuit has not settled in the second half of the run, the losses are off. Choose a longer simulation time.
- A name without a semiconductor or resistor in the circuit is an error at the symbol for the losses.
- For your own temperature coefficients and data sheet tables use the desktop application.

## Sources

- D. Graovac, M. Pürschel: IGBT Power Losses Calculation Using the Data-Sheet Parameters, Infineon application note v1.1, 2009
- Source code of the calculation: <https://github.com/jouleon/jouleon-android>
