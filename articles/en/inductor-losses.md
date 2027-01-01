# Inductor losses

> Core loss follows from the flux swing with the Steinmetz parameters of the material, winding loss from every harmonic of the current with its own AC resistance. Both depend on the temperature of the inductor, which is solved along with them.

## What is calculated

Core loss, winding loss and temperature of the filter inductor of a converter, in the analytic and in the simulated modes.

## How it is calculated

**Flux density** from the inductor current, with N turns and the core cross-section A_e:

```
B(t) = L · i(t) / (N · A_e)
```

**Core loss** with the improved generalised Steinmetz equation (iGSE), which also holds for triangular waveforms. V_e is the core volume, ΔB the peak-to-peak flux density:

```
P_v = (1/T) · ∫ k_i · |dB/dt|^α · ΔB^(β−α) dt
P_core = P_v · V_e
```

k, α and β are the Steinmetz parameters P_v = k · f^α · B̂^β for a sine; k_i follows from them.

**Winding loss** from the direct current and all harmonics h:

```
R_dc(T) = R_dc,20 · (1 + 0.00393 · (T − 20 °C))
P_cu = R_dc(T) · (I_dc² + Σ I_h² · F_R(h · f_sw))
```

F_R is the ratio of AC to DC resistance. It comes from Dowell's formula for layers, from a table, or from a [2D field solution](field-magnetic.md).

With a thermal resistance the temperature is solved together with the losses.

## Assumptions and limits

- The Steinmetz parameters hold only in their range of frequency, flux density and temperature. A note appears outside it.
- A direct current magnetises the core and raises its loss. That is not included here; a note appears when it is large.
- In the simulated modes the losses follow from the simulated current and do not act back on it.
- Dowell's formula does not know the stray field of an air gap, which can heat nearby turns strongly.

## Sources

- K. Venkatachalam, C. R. Sullivan, T. Abdallah, H. Tacca: Accurate prediction of ferrite core loss with nonsinusoidal waveforms using only Steinmetz parameters, IEEE COMPEL 2002
- P. L. Dowell: Effects of eddy currents in transformer windings, Proc. IEE 113(8), 1966
