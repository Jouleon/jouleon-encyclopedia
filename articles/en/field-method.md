# 2D field solution: the method

> The cross-section is divided into small triangles. On every triangle the field is described by a simple function, and a large system of equations joins them. The finer the mesh, the closer the result is to the exact solution.

## What is calculated

Fields, resistances, inductances, capacitances, losses and temperatures of a cross-section, either planar (long conductors) or as a body of revolution around an axis.

## How it is calculated

- **Geometry:** shapes with materials, drawn, from a template or imported from a DXF or Gmsh file.
- **Mesh:** a Delaunay triangulation that follows all edges, with a limit for the smallest angle. Where a field changes quickly, for example in the skin of a conductor, the triangles must be small.
- **Equations:** the potential is linear on each triangle (finite element method of first order). Field strength and flux density are constant on it.
- **Solution:** the system of equations is factorised directly. Every solution must then pass a test of the remaining error, see [solving linear systems](solver-linear.md).

```
K · u = b
```

u is the potential at all corners, K contains geometry and material, b the sources.

Integral values such as resistance and inductance are taken from the energy or the flux and not from the field at a single point. They are therefore much more accurate than the picture of the field:

```
error ∝ h²        (h: size of the triangles)
```

How this works inside is described in [the field solver in detail](kernel-field.md). What is solved in detail: [magnetic field and eddy currents](field-magnetic.md), [magnetic field over time](field-transient.md), [electric field and current flow](field-electric.md) and [temperature field](field-thermal.md).

## Assumptions and limits

- Two dimensions. End windings, corners and crossings do not appear. Planar results are per metre of length or for a given length.
- At sharp corners the field value grows with every refinement. Do not read a maximum there.
- The outer boundary must be far enough away, or it presses the field together.
- To check a result, calculate again with a finer mesh. It should hardly change.

## Sources

- J. Jin: The Finite Element Method in Electromagnetics, 3rd ed., Wiley 2014
- J. R. Shewchuk: Delaunay refinement algorithms for triangular mesh generation, Comput. Geom. 22, 2002
