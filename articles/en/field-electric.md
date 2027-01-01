# Electric field, capacitance and current flow

> The electric potential follows from the voltages on the conductors and the permittivity of the insulation. The charge on the conductors gives the capacitances. The same equation with the conductivity gives the resistance of a flat conductor of any shape.

## What is calculated

Field strength and potential, the capacitance matrix of several conductors, and the resistance between two contacts of a conductor sheet with its current density.

## How it is calculated

**Electric field** with the permittivity ε = ε0·ε_r and the potential φ:

```
div(ε · grad φ) = 0        E = −grad φ
```

One conductor after the other is set to 1 V, all others to 0 V. The charges on all conductors are then one column of the capacitance matrix:

```
Q_i = Σ C_ij · V_j
```

The diagonal terms are positive, the others negative. The partial capacitance between two conductors i and j is −C_ij.

**Current flow** in a sheet of the thickness d with the conductivity σ:

```
div(σ · grad φ) = 0        J = −σ · grad φ
R = V / I
```

One contact is set to 1 V, the other to 0 V. The current through a contact gives the resistance.

## Assumptions and limits

- No space charge and no breakdown: the field strength is calculated, whether the insulation withstands it is not judged.
- The current flow is for direct current and lies in the plane of the sheet.
- At sharp edges the field strength rises with every refinement of the mesh.
- See also [the method](field-method.md) for mesh and boundary.

## Sources

- J. Jin: The Finite Element Method in Electromagnetics, 3rd ed., Wiley 2014, section 4.4
- C. R. Paul: Analysis of Multiconductor Transmission Lines, 2nd ed., Wiley 2008, section 3.2
