# Controller design

> For a buck or boost converter Jouleon calculates the exact small-signal behaviour from one sample to the next and then looks for the PI or PID gains with the smallest error after a disturbance, among all that keep the wanted stability margins.

## What is calculated

The gains Kp, Ki and, for PID, Kd of a digital voltage controller, with phase margin, gain margin and crossover frequency.

## How it is calculated

The converter is described from one sampling instant to the next, with the inductor current and the output voltage as the state x and the duty cycle d:

```
x[n+1] = Φ · x[n] + γ · d[n]
```

Φ and γ follow exactly from the two circuits of a period. Nothing is averaged. The computation delay adds whole periods.

The search takes, among all gains that keep the margins at every given operating point, those with the smallest time-weighted error of the output voltage:

```
J = Σ t · |Δv_out|
```

Two disturbances count: a step of the load current by half and a step of the duty cycle by a tenth, as a change of the input voltage causes. Resonance peaks of the loop above the crossover are kept low, so that a small change does not use up the margin.

## Assumptions and limits

- Continuous conduction or a synchronous rectifier, sampling at the start of a switching period, a resistive load, no dead time.
- Small signals: during a large load step the duty cycle may reach its limit, which the design does not know.
- Check the result in the [simulation with the controller](digital-control.md).

## Sources

- D. Maksimović, R. Zane: Small-Signal Discrete-Time Modeling of Digitally Controlled PWM Converters, IEEE Trans. Power Electron. 22(6), 2007
- D. Graham, R. C. Lathrop: The synthesis of optimum transient response, Trans. AIEE 72(2), 1953
- K. J. Åström, T. Hägglund: Advanced PID Control, ISA 2006
