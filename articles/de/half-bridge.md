# Halbbrücke, analytisch

> Ein Brückenzweig mit Spule, der Leistung in beide Richtungen überträgt. Das Vorzeichen des Spulenstroms entscheidet, welcher der beiden Schalter hart schaltet. Die Durchlassverluste folgen aus den Effektivströmen beider Schalter.

## Was berechnet wird

Ströme, Verluste und Sperrschichttemperaturen einer DC-DC-Halbbrücke, die als Tiefsetzsteller (positiver Strom) oder als Hochsetzsteller (negativer Strom) arbeitet.

## Wie gerechnet wird

```
D = V_out / V_dc
I_valley = I − ΔI/2        I_peak = I + ΔI/2
I_rms,HS² = D · (I² + ΔI²/12)
I_rms,LS² = (1 − D) · (I² + ΔI²/12)
```

I ist der mittlere Spulenstrom, positiv vom Schaltknoten zum Ausgang. Der Tastgrad ist für beide Richtungen gleich.

Die Schaltverluste nutzen die Regel des Brückenzweigs, siehe [Schaltenergien](switching-energy.md):

- Tiefsetzbetrieb mit positivem Tal: Der obere Schalter schaltet bei I_valley ein und bei I_peak aus.
- Hochsetzbetrieb mit negativem Scheitel: Der untere Schalter schaltet bei |I_peak| ein und bei |I_valley| aus.
- Wechselt der Strom innerhalb der Periode das Vorzeichen, verteilen sich die Flanken auf beide Schalter.

Alle Energien werden auf V_dc skaliert. Die Verluste werden gemeinsam mit der [Sperrschichttemperatur](junction-temperature.md) gelöst.

## Annahmen und Grenzen

- Der Ausgang ist eine feste Spannung, zum Beispiel eine Batterie oder ein Zwischenkreis.
- Totzeit, Body-Dioden, Sperrverzögerung und die Ladung der Ausgangskapazitäten sind nicht enthalten.

## Quellen

- R. W. Erickson, D. Maksimović: Fundamentals of Power Electronics, 3rd ed., Springer 2020, ch. 2 and app. A
