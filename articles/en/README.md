# Jouleon encyclopedia

How each calculation of Jouleon works. [Deutsch](../de/README.md)

## Basics

- [How Jouleon calculates](overview.md)
- [Efficiency and power balance](efficiency.md)

## Losses

- [MOSFET losses](mosfet-losses.md)
- [IGBT and diode losses](igbt-diode-losses.md)
- [Switching energies: when and how much](switching-energy.md)
- [Losses from simulated waveforms](losses-from-waveforms.md)
- [Real switching edges and double-pulse test](switching-edges.md)
- [Output capacitor: ripple and loss](output-capacitor.md)
- [Losses and temperatures in the Android app](android-losses.md)

## Converters

- [Buck converter, analytic](buck.md)
- [Half bridge, analytic](half-bridge.md)
- [Boost converter, analytic](boost.md)
- [Flyback converter, analytic](flyback.md)
- [Push-pull converter, analytic](push-pull.md)
- [Phase-shifted full bridge, analytic](full-bridge.md)
- [Dual active bridge, analytic](dab.md)
- [Resonant converters CLLC and CLL, analytic](resonant.md)
- [Three-phase inverter (B6), analytic](b6-inverter.md)

## Heat and temperature

- [Junction temperature](junction-temperature.md)
- [Thermal network](thermal-network.md)
- [Temperature over time](temperature-course.md)

## Circuit and control

- [DC operating point](dc-operating-point.md)
- [Transient: waveforms over time](transient.md)
- [Steady state: switching and shooting](steady-state.md)
- [AC analysis (Bode plot)](ac-analysis.md)
- [Frequency response of a switched converter](frequency-response.md)
- [Controller in the simulation](digital-control.md)
- [Controller design](controller-design.md)
- [Saturating inductors and voltage-dependent capacitors](nonlinear-lc.md)
- [Thyristor rectifiers and firing angle](thyristor.md)
- [Spectrum, distortion and power](spectrum-power.md)

## Magnetics and passive parts

- [Inductor losses](inductor-losses.md)
- [Inductor designer](inductor-design.md)
- [Transformer designer](transformer-design.md)
- [Inductance and capacitance from dimensions](passive-values.md)
- [Losses of passive parts in your own circuit](passive-losses.md)

## EMC and mains

- [Conducted emission (150 kHz to 30 MHz)](conducted-emission.md)
- [EMC filter: design and insertion loss](emc-filter.md)
- [Radiated emission (30 MHz to 300 MHz)](radiated-emission.md)
- [Mains harmonics](mains-harmonics.md)

## 2D field

- [2D field solution: the method](field-method.md)
- [Magnetic field, inductance and eddy currents](field-magnetic.md)
- [Magnetic field over time](field-transient.md)
- [Electric field, capacitance and current flow](field-electric.md)
- [Temperature field](field-thermal.md)

## Solution methods

- [From the schematic to the system of equations](solver-equations.md)
- [Solving linear systems of equations](solver-linear.md)
- [Integration over time](solver-integration.md)
- [Switches and diodes: finding the switching instants](solver-events.md)
- [Solving non-linear equations](solver-newton.md)
- [Accuracy and how to check it](solver-accuracy.md)
- [The kernel: what happens during a run](kernel-circuit.md)
- [LU decomposition in detail](kernel-lu.md)
- [The field solver in detail](kernel-field.md)

## Design and evaluation

- [Load profile and lifetime](mission-lifetime.md)
- [Parameter sweep and optimiser](optimizer.md)
- [Surrogate model for the optimiser](surrogate.md)
- [Measurement chain](measurement-chain.md)
