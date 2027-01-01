# Magnetic field, inductance and eddy currents

> The magnetic field follows from the currents and the permeability of the materials. With alternating current eddy currents displace the current in the conductor, which raises the resistance and lowers the inductance with the frequency.

## What is calculated

Flux density, inductance matrix, DC resistance, and for alternating current the resistance R_ac(f), the inductance L(f) and the current density in the conductors. Also the stray field around an arrangement.

## How it is calculated

The unknown is the vector potential A perpendicular to the cross-section, with ν = 1/(µ0·µ_r) and the current density J.

**Direct current:**

```
−div(ν · grad A) = J
L = 2 · W / I²
```

W is the energy of the field. With a B-H curve the permeability depends on the field, and the system is solved repeatedly with Newton's method.

The formula for L holds for constant permeability. With a B-H curve Jouleon gives the apparent inductance Ψ/I and the differential inductance dΨ/dI, where Ψ is the flux linkage.

**Alternating current** in a solid conductor with the conductivity σ and the applied field strength u:

```
−div(ν · grad A) + j·ω·σ·A = σ · u
J = σ · (u − j·ω·A)
```

u is chosen so that each conductor carries its given current. Skin and proximity effect follow by themselves. The resistance comes from the loss:

```
R_ac = 2 · P / Î²
```

The skin depth shows how fine the mesh has to be:

```
δ = √(ρ / (π · f · µ0 · µ_r))
```

**Stray field.** The voltage induced in another loop follows from the difference of the vector potential at its two conductors.

## Assumptions and limits

- Alternating current is calculated with linear materials and sinusoidal quantities.
- Windings with many thin turns carry a uniform current density. Their eddy currents are not included.
- No hysteresis. Above the last point of a B-H curve the field is extrapolated.
- See also [the method](field-method.md) for mesh and boundary.

## Sources

- J. Jin: The Finite Element Method in Electromagnetics, 3rd ed., Wiley 2014, sections 4.5, 4.6 and 8.3
- P. P. Silvester, R. L. Ferrari: Finite Elements for Electrical Engineers, 3rd ed., Cambridge University Press 1996
