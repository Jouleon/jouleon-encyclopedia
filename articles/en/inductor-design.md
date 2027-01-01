# Inductor designer

> Core and air gap form a magnetic resistance, and with the number of turns it gives the inductance. From the current follow flux density, core loss, winding loss and the temperature rise of the whole inductor.

## What is calculated

Inductance, flux density, losses and temperature of an inductor made of core, material and winding, and a proposal for turns and air gap for a wanted inductance.

## How it is calculated

With the magnetic path length l_e, the air gap l_g, the cross-section A_e and the permeability µ_r:

```
R_core = (l_e − l_g) / (µ0 · µ_r · A_e)
R_gap = l_g / (µ0 · F · A_e)
L = N² / (R_core + R_gap)
```

The field spreads out at the gap. The factor F after McLyman makes the gap cross-section larger, with the window height G:

```
F = 1 + (l_g / √A_e) · ln(2 · G / l_g)
```

**Powder cores.** Their permeability falls with the field. Jouleon then solves the field for every current and gives the inductance at the direct current as well.

**Losses** as described in [inductor losses](inductor-losses.md). If the material has data for it, the loss of the core also depends on the direct field and on the temperature.

**Temperature** from the surface A_t of the wound core, in W and m²:

```
ΔT = 0.2235 · (P / A_t)^0.826
```

The losses are calculated at this temperature, and both are repeated until they agree.

## Assumptions and limits

- The temperature formula is an empirical value for natural convection in free air. Mounting on a heat sink or a fan changes it a lot.
- The factor F holds for a gap in a leg with a window beside it, not for a toroid.
- The losses in turns close to the gap are not included in Dowell's formula. A [2D field solution](field-magnetic.md) covers them.
- Hysteresis is contained only as a loss, not in the inductance.

## Sources

- R. W. Erickson, D. Maksimović: Fundamentals of Power Electronics, 3rd ed., Springer 2020, chapter on basic magnetics theory
- C. W. T. McLyman: Transformer and Inductor Design Handbook, 3rd ed., Marcel Dekker 2004, ch. 8
