# Netzoberschwingungen

> Der berechnete Netzstrom wird bis zur Ordnung 40 in seine Harmonischen zerlegt und mit den Tabellen der IEC 61000-3-2 oder IEC 61000-3-12 verglichen. Der Vergleich zeigt Abstände und sagt nicht, ob ein Gerät die Norm einhält.

## Was berechnet wird

Die Oberschwingungsströme eines Geräts am Netz, ihre Grenzwerte und Abstände sowie Verzerrung, Leistung und Leistungsfaktor am Eingang.

## Wie gerechnet wird

Die Harmonischen kommen aus ganzen Netzperioden des Laufs, wie unter [Spektrum, Verzerrung und Leistung](spectrum-power.md) beschrieben. Der Grenzwert jeder Ordnung hängt von der Klasse ab:

- Klasse A und B: feste Werte in Ampere.
- Klasse C (Beleuchtung): bezogen auf den Grundschwingungsstrom.
- Klasse D: in Ampere je Watt Wirkleistung.
- IEC 61000-3-12 (16 bis 75 A): bezogen auf einen Bezugsstrom, abhängig von der Kurzschlussleistung des Anschlusses. Zwischen zwei Zeilen der Tabelle wird interpoliert.

```
R_sce = S_sc / S_equ
```

R_sce ist das Kurzschlussverhältnis des Anschlusses: Kurzschlussleistung geteilt durch Nennleistung des Geräts.

## Annahmen und Grenzen

- Der Lauf muss eingeschwungen und die Netzspannung ein sauberer Sinus sein. Ist das nicht so, erscheinen Hinweise.
- Die Klasse wählst du. Ob es die richtige für das Gerät ist, sagt die Norm.
- Die Mittelung der Messung nach IEC 61000-4-7 ist nicht Teil der Rechnung.
- Kein Ergebnis sagt, dass die Norm eingehalten ist.

## Quellen

- IEC 61000-3-2, IEC 61000-3-12, IEC 61000-4-7
- IEEE Std 1459-2010
