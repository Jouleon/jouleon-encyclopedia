# Resonant converters CLLC and CLL, analytic

> The steady state of the resonant tank is solved exactly, with the square-wave voltages of both bridges and the on-resistance of the switches. The usual first-harmonic approximation is not used for the losses.

## What is calculated

Tank currents, transferred power, switched currents, zero-voltage switching, losses and junction temperatures of a CLLC or a bidirectional CLL converter between two DC voltages.

## How it is calculated

Between two switching instants the circuit of resonant capacitors, series inductances and magnetizing inductance is linear. Its state x follows from a matrix exponential, so no time steps are needed:

```
x(t + Δt) = exp(A · Δt) · x(t) + (part from the constant sources)
```

The two half periods mirror each other. Newton's method finds the initial state that fulfils

```
x(T/2) = −x(0)
```

The instants at which the rectifier starts and stops conducting are located on this solution.

From the currents follow the RMS value and the conduction loss of each switch, and the current at the moment of switching. If it lags the voltage, the driving bridge turns on at zero voltage. With output capacitance and dead time given, Jouleon checks whether the charge is enough to swing the node; otherwise C_oss · V_r² is lost. The receiving bridge switches at zero current.

The losses are solved together with the [junction temperature](junction-temperature.md), because the on-resistance acts on the tank.

## Assumptions and limits

- Synchronous rectification with ideal timing. The dead time does not act on the tank.
- No winding and no core resistance.
- All four switches of a bridge act on the tank with their mean on-resistance.

## Sources

- T. J. Aprille, T. N. Trick: Steady-state analysis of nonlinear circuits with periodic inputs, Proc. IEEE 60(1), 1972
- A. Hillers, D. Christen, J. Biela: Design of a highly efficient bidirectional isolated LLC resonant converter, EPE-PEMC 2012
- C. Moler, C. Van Loan: Nineteen dubious ways to compute the exponential of a matrix, twenty-five years later, SIAM Review 45, 2003
