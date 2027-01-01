# Messkette

> Das berechnete Signal durchläuft einen Sensor mit begrenzter Bandbreite, Offset und Rauschen und danach einen Wandler mit Datenrate, Filter und Auflösung. Das Ergebnis zeigt, was ein Regler oder Datenlogger wirklich sehen würde.

## Was berechnet wird

Das abgetastete Signal hinter Sensor und Wandler, seine Verzögerung, Dämpfung, Rauschen und Quantisierungsfehler sowie die Frequenzen, die durch die Abtastung falsch erscheinen (Aliasing).

## Wie gerechnet wird

**Sensor** mit der Empfindlichkeit S und der Bandbreite f_bw als Tiefpass erster Ordnung, mit Offset, Rauschen und begrenztem Bereich:

```
H(f) = S / (1 + j·f/f_bw)
```

**Wandler** mit der Datenrate f_data und einem Sinc-Filter der Ordnung N, wie in Delta-Sigma-Wandlern (T = 1/f_data):

```
|H(f)| = |sin(π·f·T) / (π·f·T)|^N
Verzögerung = N · T / 2
LSB = (v_max − v_min) / 2^bits
Quantisierungsfehler (effektiv) = LSB / √12
```

N = 0 ist ein Wandler ohne Filter, der nur abtastet.

**Aliasing.** Ein Signal über der halben Datenrate erscheint bei einer falschen, niedrigeren Frequenz:

```
f_alias = |f − round(f / f_data) · f_data|
```

## Annahmen und Grenzen

- Die Blöcke beschreiben das Verhalten und kein bestimmtes Bauteil. Nimm die Werte aus den Datenblättern.
- Der Modulatortakt eines Delta-Sigma-Wandlers ist nicht enthalten. Störungen nahe seinen Vielfachen muss der Sensor dämpfen.
- Das Rauschen ist normalverteilt und nutzt einen festen Startwert, damit sich eine Rechnung wiederholen lässt.

## Quellen

- R. Schreier, G. C. Temes: Understanding Delta-Sigma Data Converters, Wiley 2005
- A. V. Oppenheim, R. W. Schafer: Discrete-Time Signal Processing, 3rd ed., Pearson 2010, ch. 4
