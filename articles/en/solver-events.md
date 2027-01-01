# Switches and diodes: finding the switching instants

> Between two switching instants the circuit is linear. Jouleon finds each instant at which a gate or a diode changes, ends the step exactly there, determines the new state of all diodes and goes on with the new circuit.

## What is calculated

The instants at which switches, diodes, IGBTs and thyristors change their state, and the currents and voltages just before and just after.

## How it is calculated

**Gate edges** are known in advance. A time step always ends exactly on them.

**Diodes** change by themselves. A conducting diode turns off where its current goes through zero. A blocking one turns on where its voltage reaches the forward voltage V_F0. If a step crosses such a point, the instant is found with a straight line between both ends of the step, here for the current i:

```
t_0 = t + h · i(t) / (i(t) − i(t+h))
```

The step is then repeated up to t_0, several times if necessary, because the real curve is not straight.

**The new state.** At the instant itself capacitor voltages and inductor currents cannot jump. Jouleon holds them and solves the circuit once more:

- At a gate edge all diodes start as blocking.
- If a diode carries a negative current, the one with the most negative is turned off. Otherwise the one with the largest excess of forward voltage is turned on.
- This is repeated with one diode at a time until every diode fits its condition.

So a freewheeling diode takes over the current of an inductor at the same instant at which the switch opens. Both values, before and after, are stored, and the plot shows a vertical edge. The [switching losses](losses-from-waveforms.md) use exactly these values.

**IGBTs** behave like a diode that may only conduct while the gate is on. **Thyristors** need the gate only to turn on and conduct until their current ends, see [thyristor](thyristor.md).

## Assumptions and limits

- An edge takes no time here. Its loss comes from datasheet energies, and its shape only from [real switching edges](switching-edges.md).
- A switch without resistance in a loop of only capacitors or voltage sources would be a short circuit. Jouleon reports an error; a small resistance helps.
- If an inductor current has no path left, it drops to zero at once and its energy counts as lost. A real part would go into avalanche.

## Sources

- J. Vlach, K. Singhal: Computer Methods for Circuit Analysis and Design, 2nd ed., Van Nostrand Reinhold 1994, ch. 13
