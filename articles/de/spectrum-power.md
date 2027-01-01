# Spektrum, Verzerrung und Leistung

> Der berechnete Verlauf wird über ganze Perioden der Grundschwingung in seine Harmonischen zerlegt. Aus den Harmonischen folgt die Verzerrung THD, aus Spannung und Strom die Wirk-, Blind- und Scheinleistung und der Leistungsfaktor.

## Was berechnet wird

Der Effektivwert jeder Harmonischen eines Signals, die gesamte harmonische Verzerrung und die Leistungswerte eines Paars aus Spannung und Strom.

## Wie gerechnet wird

Die Fourierreihe wird für die geraden Stücke zwischen den Zeitpunkten exakt berechnet. Mit Y_h als Effektivwert der Harmonischen der Ordnung h (ab h = 2 summiert):

```
THD_F = √(Σ Y_h²) / Y_1
THD_R = √(Σ Y_h²) / Y_rms
```

THD_F bezieht sich auf die Grundschwingung, THD_R auf den Effektivwert des ganzen Signals.

```
P = Mittelwert von v · i       Wirkleistung
S = V_rms · I_rms              Scheinleistung
Q_1 = V_1 · I_1 · sin φ_1      Grundschwingungsblindleistung
λ = P / S                      Leistungsfaktor
```

λ enthält Verzerrung und Phasenverschiebung, cos φ_1 nur die Phasenverschiebung der Grundschwingung.

Bei drei Phasen sind P, Q_1 und S die Summen über die Phasen.

Zu den Grenzwerten am Netz siehe [Netzoberschwingungen](mains-harmonics.md).

## Annahmen und Grenzen

- Die Grundfrequenz muss stimmen und das Signal eingeschwungen sein. Sonst verteilt sich eine Linie auf ihre Nachbarn.
- Die höchste Ordnung begrenzt den THD. Am Netz ist die Ordnung 40 üblich.
- Die Zeitpunkte des Laufs begrenzen die höchste sinnvolle Frequenz.

## Quellen

- IEEE Std 1459-2010, section 3.1.2
- IEC 61000-4-7: harmonics and interharmonics measurement
