# Temperature field

> Heat flows from the places where losses arise to cooled boundaries. The temperature in the cross-section follows from the thermal conductivity of the materials, either for the steady state or over time. The losses can come directly from the eddy current calculation.

## What is calculated

The temperature at every point of a cross-section, the highest temperature, and the heat that leaves through each boundary.

## How it is calculated

With the thermal conductivity λ, the heat capacity per volume ρc and the heat source q:

```
steady state:  −div(λ · grad T) = q
over time:     ρc · ∂T/∂t − div(λ · grad T) = q(t)
```

Three kinds of boundary are possible:

- a fixed temperature, for example a heat sink,
- convection, where h is the heat transfer coefficient,
- no heat flow (insulated or symmetric). This applies wherever nothing is set.

```
heat flow per area = h · (T − T_amb)
```

**Coupling.** The loss density from the [eddy current calculation](field-magnetic.md) can be used as a source. As the resistance of copper rises with the temperature, both calculations are repeated until they agree.

Jouleon compares the heat that is produced with the heat that leaves. Both must be equal in the steady state.

## Assumptions and limits

- h is a value you enter. The flow of air or water is not calculated, and h often is the least certain value.
- Radiation is included only as far as you add it to h.
- Two dimensions: heat flow along the conductor does not appear.
- Contact resistances between layers need a thin layer of their own.

## Sources

- F. P. Incropera, D. P. DeWitt: Fundamentals of Heat and Mass Transfer, 6th ed., Wiley 2007
- V. Thomée: Galerkin Finite Element Methods for Parabolic Problems, 2nd ed., Springer 2006
