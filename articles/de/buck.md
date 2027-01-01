# Tiefsetzsteller, analytisch

> Tastgrad und Stromwelligkeit folgen aus dem Spannungs-Zeit-Gleichgewicht eines idealen synchronen Tiefsetzstellers. Daraus kommen die Effektivströme beider Schalter, die Durchlassverluste und die Schaltverluste am Scheitel und im Tal des Spulenstroms.

## Was berechnet wird

Tastgrad, Ströme, Verluste und Sperrschichttemperaturen eines synchronen Tiefsetzstellers im nicht lückenden Betrieb.

## Wie gerechnet wird

```
D = V_out / V_in
ΔI = V_out · (1 − D) / (L · f_sw)
I_valley = I_out − ΔI/2        I_peak = I_out + ΔI/2
I_rms,HS² = D · (I_out² + ΔI²/12)
I_rms,LS² = (1 − D) · (I_out² + ΔI²/12)
```

HS ist der obere, LS der untere Schalter. Der Durchlassverlust folgt aus dem Effektivstrom, siehe [Verluste im MOSFET](mosfet-losses.md).

Bei positivem Talstrom schaltet nur der obere Schalter hart: Er schaltet bei I_valley ein und bei I_peak aus, beides gegen V_in. Ist die Welligkeit so groß, dass das Tal negativ wird, schaltet stattdessen der untere Schalter hart aus und der obere spannungslos ein, siehe [Schaltenergien](switching-energy.md).

Die Verluste werden dann gemeinsam mit der [Sperrschichttemperatur](junction-temperature.md) gelöst. Verluste der Spule und des Ausgangskondensators werden getrennt berechnet, siehe [Spulenverluste](inductor-losses.md) und [Ausgangskondensator](output-capacitor.md).

## Annahmen und Grenzen

- Ideale Schalter für die Ströme: Spannungsabfälle ändern den Tastgrad nicht.
- Beide Schalter werden im Wechsel angesteuert, deshalb darf der Strom negativ werden. Lückbetrieb gibt es nicht.
- Totzeit, Leiten der Body-Diode und die Ladung der Ausgangskapazitäten sind nicht enthalten.
- Für diese Effekte gibt es die simulierten Modi, siehe [eingeschwungener Zustand](steady-state.md).

## Quellen

- R. W. Erickson, D. Maksimović: Fundamentals of Power Electronics, 3rd ed., Springer 2020, ch. 2 and app. A
