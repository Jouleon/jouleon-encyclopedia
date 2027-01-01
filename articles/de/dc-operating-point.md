# Gleichstrom-Arbeitspunkt

> Jeder Kondensator ist offen und jede Spule ein Kurzschluss. Die übrigen Knotengleichungen liefern alle Spannungen und Ströme auf einmal.

## Was berechnet wird

Die Spannungen aller Knoten und die Ströme aller Zweige, wenn sich nichts mehr ändert.

## Wie gerechnet wird

Jouleon nutzt die modifizierte Knotenanalyse. An jedem Knoten ist die Summe der Ströme null, und jede Spannungsquelle und jede Spule bringt ihren Strom als weitere Unbekannte mit. x enthält die Knotenspannungen und die Zweigströme:

```
A · x = b
```

Kondensatoren kommen nicht vor, Spulen haben die Spannung null. Das System wird direkt mit einer LU-Zerlegung gelöst, siehe [vom Schaltplan zum Gleichungssystem](solver-equations.md) und [lineare Gleichungssysteme lösen](solver-linear.md).

Hat die Schaltung Schalter und Dioden, werden zuerst deren Zustände gebraucht. Die Schalter folgen ihrem Gate-Signal am Anfang des Laufs, und jede Diode ist so ein- oder ausgeschaltet, dass Strom und Spannung passen: Eine leitende Diode führt positiven Strom, an einer sperrenden liegt weniger als ihre Schleusenspannung.

## Annahmen und Grenzen

- Mit Schaltern ist das Ergebnis der Zustand zum Zeitpunkt null, mit den Schaltern so, wie ihre Gate-Signale dann stehen. Es ist nicht der Mittelwert über eine Schaltperiode. Siehe dazu [eingeschwungener Zustand](steady-state.md).
- Eine Schaltung braucht einen Masseknoten, und jeder Knoten braucht einen Weg für Gleichstrom.
- Ein idealer Operationsverstärker hat keine Aussteuergrenzen.

## Quellen

- C. W. Ho, A. E. Ruehli, P. A. Brennan: The modified nodal approach to network analysis, IEEE Trans. Circuits Syst. 22(6), 1975
- J. Vlach, K. Singhal: Computer Methods for Circuit Analysis and Design, 2nd ed., Van Nostrand Reinhold 1994
