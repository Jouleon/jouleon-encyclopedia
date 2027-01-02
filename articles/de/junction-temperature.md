# Sperrschichttemperatur

> Die Verluste hängen von der Sperrschichttemperatur ab und die Sperrschichttemperatur von den Verlusten. Jouleon wiederholt beide Rechnungen, bis sie zusammenpassen. Läuft die Temperatur davon, gibt es kein stabiles Ergebnis, und Jouleon meldet das.

## Was berechnet wird

Die stationäre Sperrschichttemperatur T_j jedes Halbleiters zusammen mit seinem Verlust bei dieser Temperatur.

## Wie gerechnet wird

Ein Bauteil mit eigenem Weg zur Umgebung:

```
T_j = T_a + R_th,ja · P(T_j)
```

Mehrere Bauteile auf einem gemeinsamen Kühlkörper, R_sa ist der Widerstand vom Kühlkörper zur Umgebung:

```
T_s = T_a + R_sa · Σ P
T_j,k = T_s + (R_jc,k + R_cs,k) · P_k(T_j,k)
```

Die Rechnung beginnt bei Umgebungstemperatur, wertet die Verluste aus, berechnet neue Temperaturen und beginnt von vorn. Sie endet, wenn sich die Temperaturen um weniger als eine kleine Toleranz ändern.

Pendelt die Rechnung bei einem einzelnen Bauteil, zum Beispiel weil ein Verlust mit der Temperatur steil fällt, wird sie mit kleineren Schritten wiederholt. Die Lösung ändert sich dadurch nicht. Das Gleiche geschieht in einer Schaltung mit einem Widerstand, der sich mit der Temperatur ändert. Zum Verfahren siehe [nichtlineare Gleichungen lösen](solver-newton.md).

**Thermisches Weglaufen.** Steigt der Verlust mit der Temperatur schneller, als der Kühlkörper die Wärme abführt, gibt es keine stabile Temperatur:

```
R_th · dP/dT > 1
```

Jouleon erkennt das und meldet es.

In den simulierten Modi der Desktop-Anwendung wird die Schaltung bei den neuen Temperaturen erneut simuliert, weil Einschaltwiderstand und Flussspannung auf die Ströme wirken. Die Android-App behält die Verläufe für die Verluste bei; nur die Kurven in ihrem Plot werden mit der Temperatur neu simuliert.

## Annahmen und Grenzen

- Das Ergebnis ist die mittlere Temperatur im eingeschwungenen Zustand. Die Welligkeit innerhalb einer Periode und die Erwärmung beschreibt der Artikel [Temperaturverlauf](temperature-course.md).
- Jedes Bauteil hat eine Temperatur. Unterschiede über den Chip oder zwischen parallelen Chips kommen nicht vor.
- Die Wärmewiderstände sind konstant, siehe [Wärmenetz](thermal-network.md).

## Quellen

- A. Wintrich et al.: Application Manual Power Semiconductors, 2nd ed., SEMIKRON 2015, chapter on thermal behaviour
- Infineon AN2008-03: Thermal equivalent circuit models
