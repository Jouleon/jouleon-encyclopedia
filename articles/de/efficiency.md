# Wirkungsgrad und Leistungsbilanz

> Der Wirkungsgrad ist die abgegebene Leistung geteilt durch die aufgenommene. Gezählt werden nur die Verluste, die im Ergebnis stehen. Bei einer Simulation zeigt die Bilanz aller Leistungen auch, wie genau der Lauf ist.

## Was berechnet wird

Der Wirkungsgrad η eines Wandlers und bei einer simulierten Schaltung die Bilanz zwischen der Leistung der Quellen und der Leistung, die zu Wärme wird.

## Wie gerechnet wird

Mit der Ausgangsleistung P_out und der Summe der berechneten Verluste P_loss (erste Zeile: Leistung zum Ausgang, zweite Zeile: Leistung vom Ausgang):

```
power to the output:    η = P_out / (P_out + P_loss)
power from the output:  η = (|P_out| − P_loss) / |P_out|
```

Die zweite Zeile gilt, wenn die Leistung rückwärts fließt, zum Beispiel bei einer Halbbrücke im Hochsetzbetrieb oder einem Wechselrichter im Generatorbetrieb. Der Ausgang ist dann der Eingang.

Eine Simulation summiert die Energien aller Elemente über das Mittelungsfenster:

```
P_sources = P_dissipated + ΔE_stored / T
```

P_dissipated ist die Wärme in Widerständen, Schaltern und Dioden der simulierten Schaltung, ΔE_stored die Änderung der Energie in Spulen und Kondensatoren, T die Länge des Fensters. Im eingeschwungenen Zustand ist ΔE_stored fast null.

## Annahmen und Grenzen

- Der Wirkungsgrad enthält nur, was aufgeführt ist: Halbleiter sowie Spule, Kondensator und Klemmung, wo die Studie sie hat. Gate-Ansteuerung, Regelung, Lüfter und Kabel sind nicht enthalten.
- Schaltverluste stammen aus Datenblattenergien und kommen zu den simulierten Durchlassverlusten hinzu. In der Bilanz der idealen Schaltung sind sie nicht enthalten.
- Geht die Bilanz nicht auf, sind die Zeitschritte zu lang oder das Fenster ist kein ganzes Vielfaches der Periode.

## Quellen

- R. W. Erickson, D. Maksimović: Fundamentals of Power Electronics, 3rd ed., Springer 2020, ch. 3
