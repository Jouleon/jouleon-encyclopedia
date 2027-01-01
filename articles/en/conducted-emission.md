# Conducted emission (150 kHz to 30 MHz)

> The circuit is simulated in the steady state with an artificial network between supply and converter. The voltage at its measuring ports is split into harmonics and shown in dBµV next to the limit lines. The result is a design aid and no proof of conformity.

## What is calculated

The disturbance voltage of both lines over the frequency, its common-mode and differential-mode part, and the margin to a limit line.

## How it is calculated

**Waveforms.** The circuit is simulated, either with ideal switches or with [real edges](switching-edges.md). Parasitic inductances and capacitances that you enter are part of it.

**From the devices to the measuring port.** Each semiconductor is replaced by a source with its simulated waveform. The rest of the circuit is linear, so one AC calculation per harmonic gives the voltage at the artificial network exactly, even 100 dB below the DC link voltage.

**Level** of a harmonic with the RMS value V:

```
level = 20 · log10(V / 1 µV)
V_cm = (V_1 + V_2) / 2        V_dm = (V_1 − V_2) / 2
```

**Receiver.** With a constant switching frequency only one line lies within the 9 kHz bandwidth of the receiver, and peak, quasi-peak and average detector show the same. For sine PWM and mains rectifiers many lines fall into it. Jouleon then calculates the three detectors after CISPR 16-1-1 with their time constants.

## Assumptions and limits

- Only what is drawn or entered is included. Coupling through fields, the inductance of the wiring and the parasitics of the parts often decide above some 10 MHz.
- With ideal switches the levels at high frequencies are too high, because a real edge needs time.
- A margin to the limit line is not a passed test. Only a measurement shows that.

## Sources

- CISPR 16-1-1: specification for radio disturbance and immunity measuring apparatus
- C. A. Desoer, E. S. Kuh: Basic Circuit Theory, McGraw-Hill 1969, ch. 16
