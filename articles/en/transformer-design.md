# Transformer designer

> The ampere-turns of all windings add up to zero. From the order of the layers follows the magnetic field in the window, and from it the copper loss of every layer and the leakage inductance. The applied voltage gives the flux and the core loss.

## What is calculated

Copper loss of every winding, core loss, magnetizing inductance, leakage inductance and temperature of a transformer with any order of layers.

## How it is calculated

**Field in the window.** Every layer adds its ampere-turns. Interleaved windings keep the field low, and with it the losses and the leakage.

**Copper loss** of a layer for each harmonic, with F_a and F_b as the ampere-turns on both sides and N as the turns of the layer:

```
P = R_dc / N² · ((F_b − F_a)² · φ1 + 2 · F_a · F_b · φ2)
```

φ1 and φ2 are Dowell's functions of the ratio of layer thickness to skin depth. φ1 stands for the skin effect, φ2 for the proximity effect.

**Leakage inductance** from the energy of the field in the window, with the window height h_w:

```
½ · L_σ · I² = ½ · µ0 · ∫ H² dV
```

**Flux** from the voltage, for a bridge with the duty cycle D:

```
ΔB = V · D / (2 · f · N · A_e)
```

Core loss and temperature follow as in the [inductor designer](inductor-design.md).

## Assumptions and limits

- The currents of all windings have the same shape. A flyback, whose windings conduct one after the other, does not fit.
- The magnetizing current is neglected in the copper loss.
- The leakage inductance holds for low frequencies and for a window that is much higher than the winding is thick.
- Litz wire is not modelled. Enter a table of the AC resistance instead.

## Sources

- P. L. Dowell: Effects of eddy currents in transformer windings, Proc. IEE 113(8), 1966
- J.-P. Vandelac, P. D. Ziogas: A novel approach for minimizing high-frequency transformer copper losses, IEEE Trans. Power Electron. 3(3), 1988
- C. W. T. McLyman: Transformer and Inductor Design Handbook, 3rd ed., Marcel Dekker 2004
