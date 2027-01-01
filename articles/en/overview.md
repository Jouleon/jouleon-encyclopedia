# How Jouleon calculates

> Every number comes from the calculation core, never from the AI assistant. Which path is used depends on the page and the simulation mode: closed formulas, a simulation of the circuit, a load profile or a 2D field solution.

## What is calculated

Jouleon calculates losses, temperatures, waveforms, emissions and fields of power electronics. The book symbol next to a result opens the article on the calculation that produced it.

## How it is calculated

There are four simulation modes for a converter:

- **Analytic** (mode 1): closed formulas for the currents of an ideal converter give the losses. For most converters this takes microseconds and is the best start. Each converter has its own article, for example [buck](buck.md) or [three-phase inverter](b6-inverter.md).
- **Switching** (mode 2): the circuit is integrated period after period until it repeats, see [steady state](steady-state.md).
- **Shooting** (mode 3): Newton's method looks for the steady state directly. The result is the same as in mode 2, usually much faster.
- **Load profile** (mode 4): the operating point changes over time, and the heat capacities decide how fast the junctions follow, see [load profile and lifetime](mission-lifetime.md).

In all modes the losses depend on the junction temperature and the junction temperature depends on the losses. Jouleon solves both together, see [junction temperature](junction-temperature.md).

A circuit of your own is always simulated, and so is every circuit in the Android app, see [transient](transient.md) and [losses from waveforms](losses-from-waveforms.md). Inductances, resistances and eddy currents of a geometry come from a [2D field solution](field-method.md).

How the equations behind this are solved is described under Solution methods, starting with [from the schematic to the system of equations](solver-equations.md). How accurate that is, is described under [accuracy](solver-accuracy.md).

The assistant only starts these calculations and explains the results. It does not calculate itself.

## Assumptions and limits

- A result is only as good as its data. Values of parts named `example-...` are illustrative and not from a data sheet.
- Every model leaves something out. The section "Assumptions and limits" of each article says what.
- A simulation does not replace a measurement. No result states that a product meets a standard.

## Sources

- Jouleon calculation core: <https://github.com/jouleon/jouleon-core>
- Jouleon field solver: <https://github.com/jouleon/jouleon-fem2d>
