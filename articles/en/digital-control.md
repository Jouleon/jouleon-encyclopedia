# Controller in the simulation

> The controller works like a microcontroller: it samples at fixed instants, calculates, and the new duty cycle takes effect only at the start of a switching period. The circuit between the samples is simulated as usual.

## What is calculated

The waveforms of a converter in closed loop, for example after a load step, together with the duty cycle over time.

## How it is calculated

At every sampling instant the controller gets the voltages and currents right before the instant. Its result is available after the computation delay and is taken over at the start of the next switching period, as in a real PWM unit.

A PI controller calculates at each sample k with the sampling period t_s:

```
e[k] = v_ref − v[k]
integral[k] = integral[k−1] + Ki · t_s · e[k]
d[k] = integral[k] + Kp · e[k]
```

The duty cycle is limited to its range. While it is at a limit and the error pushes further in that direction, the integral part is held, so that it does not run away.

In the desktop application the controller can also be a script. It can set frequency, phase shift and switch states, and react to comparators at once, for example for current control with a peak value.

The Android app has the PI controller without computation delay: a sample at the start of a switching period already sets the duty cycle of that period. The gains for a wanted stability can be [calculated](controller-design.md) in the desktop application.

## Assumptions and limits

- The controller calculates with full precision. The resolution of the converter and the PWM counter does not appear.
- Sensors are ideal unless they are modelled, see [measurement chain](measurement-chain.md).
- A closed loop is always a [transient](transient.md). The direct search for the [steady state](steady-state.md) does not know the inner state of a controller.

## Sources

- S. Buso, P. Mattavelli: Digital Control in Power Electronics, 2nd ed., Morgan & Claypool 2015, ch. 2 and 3
