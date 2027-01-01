# Inductance and capacitance from dimensions

> The L/C calculator uses closed formulas for cores, wires, cables, traces and plates, and for filters from a wanted ripple. Each formula has a range in which it holds.

## What is calculated

An inductance or capacitance from dimensions, material and turns, or from a wanted ripple or resonant frequency.

## How it is calculated

**Core with air gap:** magnetic resistance as in the [inductor designer](inductor-design.md). With the catalogue value A_L:

```
L = A_L · N²
```

**Plate and multilayer capacitor** with k layers, area A and distance d:

```
C = ε0 · ε_r · A · k / d
```

**Series resistance** from the loss angle:

```
ESR = tan δ / (2π · f · C)
```

**Conductors** per metre, here at high frequency: a wire pair with radius r and distance D, and a coaxial cable with the radii a and b:

```
wire pair:  L' = µ0/π · arcosh(D / (2r))
coaxial:    L' = µ0/(2π) · ln(b/a)      C' = 2π·ε0·ε_r / ln(b/a)
```

Traces above a ground plane follow Hammerstad's microstrip formulas.

**Resonant tank** from resonant frequency f_r and characteristic impedance Z_0:

```
L_r = Z_0 / (2π · f_r)        C_r = 1 / (2π · f_r · Z_0)
```

**Filters** from the ripple, see [output capacitor](output-capacitor.md).

## Assumptions and limits

- Wires are much longer than they are thick or apart. Ends and bends are not included.
- The plate formula neglects the field at the edges.
- Ceramic capacitors lose capacitance with the DC voltage. This needs the curve from the data sheet, see [voltage-dependent capacitors](nonlinear-lc.md).
- For any other shape use the [2D field solution](field-method.md).

## Sources

- F. W. Grover: Inductance Calculations, Van Nostrand 1946
- D. M. Pozar: Microwave Engineering, 4th ed., Wiley 2012, section 3.8
- C. W. T. McLyman: Transformer and Inductor Design Handbook, 3rd ed., Marcel Dekker 2004
