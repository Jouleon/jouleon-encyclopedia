# The kernel: what happens during a run

> The calculation core first checks the circuit and numbers its unknowns. Then it goes from step to step: choose a length, solve the system of equations, check the error, look for switching instants. At the end it turns the waveforms into losses and temperatures.

## What is calculated

This article follows one run through the calculation core jouleon-core, from the drawn circuit to the loss of a device. The core only calculates. It reads no files, has no network access and no user interface, and the same version gives the same result for the same input.

## How it is calculated

**1. Preparation**

- The schematic becomes a list of elements with their nodes. Invalid values, missing ground and impossible connections are reported here.
- Every node voltage and every source, inductor and winding current gets its number in the vector of unknowns, see [from the schematic to the system of equations](solver-equations.md).
- The start state is zero, given by the user, or the [DC operating point](dc-operating-point.md).

**2. Main loop.** x holds the capacitor voltages and inductor currents, h is the step length:

```
while t < t_stop:
    t1 = min(t + h, next gate edge, end of the period)
    solve A(h, switch states) · s = b(x, sources)
    r  = largest error / allowed error
    if r > 1:
        shorten h, repeat the step
    else if a diode changes its state before t1:
        repeat the step up to that instant
    else:
        accept: t = t1, store the values
        at a gate edge or diode change:
            determine the new switch states
            solve once more with x held
        choose the next h from r
```

**3. Step length.** From the error ratio r follows a factor for the next step. p is the order of the error estimate, 2 for the trapezoidal rule:

```
factor = 0.9 · r^(−1/(p+1)),   limited to 0.2 … 2
```

Step lengths are not free. They come from the ladder h_max, h_max/√2, h_max/2, h_max/(2·√2) and so on. So the same matrices return, and their factors can be used again, see [LU decomposition in detail](kernel-lu.md).

**4. Steady state.** In the switching and shooting modes an outer loop repeats whole periods until the beginning and the end agree, see [steady state](steady-state.md).

**5. Losses.** From the waveforms of the averaging window follow the conduction losses by integration and the switching losses from the current and voltage at each edge, see [losses from waveforms](losses-from-waveforms.md).

**6. Temperature.** If a thermal model exists, the losses give new junction temperatures, these give new on-state values, and steps 2 to 5 start again until nothing changes, see [junction temperature](junction-temperature.md).

## Assumptions and limits

- One run uses one processor core, because each step needs the result of the one before. Independent runs, such as the points of a sweep, are spread over several cores by the app.
- A step that would become shorter than one billionth of h_max is an error. Usually the circuit then contains something that no real circuit does, such as a switch that short-circuits a capacitor.
- After 20 million steps the run ends with an error.

## Sources

- Source code of the main loop: <https://github.com/jouleon/jouleon-core/blob/main/src/circuit/switching.rs>
- E. Hairer, S. P. Nørsett, G. Wanner: Solving Ordinary Differential Equations I, 2nd ed., Springer 1993, ch. II.4 (step length control)
