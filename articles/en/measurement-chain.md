# Measurement chain

> The calculated signal passes a sensor with limited bandwidth, offset and noise and then a converter with its data rate, filter and resolution. The result shows what a controller or data logger would really see.

## What is calculated

The sampled signal after sensor and converter, its delay, damping, noise and quantisation error, and the frequencies that appear falsely through sampling (aliasing).

## How it is calculated

**Sensor** with the sensitivity S and the bandwidth f_bw as a low-pass filter of first order, with offset, noise and a limited range:

```
H(f) = S / (1 + j·f/f_bw)
```

**Converter** with the data rate f_data and a sinc filter of the order N, as in delta-sigma converters (T = 1/f_data):

```
|H(f)| = |sin(π·f·T) / (π·f·T)|^N
delay = N · T / 2
LSB = (v_max − v_min) / 2^bits
quantisation error (RMS) = LSB / √12
```

N = 0 is a converter without a filter that only samples.

**Aliasing.** A signal above half the data rate appears at a wrong, lower frequency:

```
f_alias = |f − round(f / f_data) · f_data|
```

## Assumptions and limits

- The blocks describe the behaviour and not a certain part. Take the values from the data sheets.
- The modulator clock of a delta-sigma converter is not included. Disturbances close to its multiples have to be damped by the sensor.
- The noise is normally distributed and uses a fixed start value, so that a calculation can be repeated.

## Sources

- R. Schreier, G. C. Temes: Understanding Delta-Sigma Data Converters, Wiley 2005
- A. V. Oppenheim, R. W. Schafer: Discrete-Time Signal Processing, 3rd ed., Pearson 2010, ch. 4
