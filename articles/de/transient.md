# Zeitverlauf

> Die Gleichungen der Schaltung werden in kleinen Schritten integriert, deren Länge dem Fehler folgt. Jeder Schaltzeitpunkt und jeder Nulldurchgang eines Diodenstroms wird genau getroffen, weil sich die Schaltung dort ändert.

## Was berechnet wird

Alle Knotenspannungen und Zweigströme über der Zeit, vom Start bis zum gewählten Ende.

## Wie gerechnet wird

Zwischen zwei Schaltzeitpunkten ist die Schaltung linear. Spulen und Kondensatoren werden mit der Trapezregel integriert, hier für einen Kondensator mit dem Schritt h:

```
v(t+h) = v(t) + h/(2·C) · (i(t) + i(t+h))
```

**Schrittweite.** Nach jedem Schritt wird der Fehler aus den letzten Punkten geschätzt. Ist er zu groß, wird der Schritt kürzer wiederholt. Ist er klein, wird der nächste Schritt länger. Mehr dazu: [Integration über der Zeit](solver-integration.md).

**Schalter und Dioden.** Eine Gate-Flanke ist immer ein Zeitpunkt. Eine Diode schaltet aus, wo ihr Strom durch null geht, und ein, wo ihre Spannung die Schleusenspannung erreicht. Dieser Augenblick wird im Schritt gesucht, und die Rechnung geht von dort mit der neuen Schaltung weiter. Die Ströme der Spulen und die Spannungen der Kondensatoren bleiben dabei gleich. Mehr dazu: [Schalter und Dioden](solver-events.md).

**Schaltungen ohne Schalter** werden mit einem Verfahren vierter Ordnung (SDIRK4) integriert, wo der Fehler die Schrittweite bestimmt.

## Annahmen und Grenzen

- Schalter sind ideal: Sie haben eingeschaltet einen Widerstand, ausgeschaltet einen sehr hohen, und wechseln sofort. Überschwinger und Schwingungen einer Flanke kommen nicht vor, siehe [reale Schaltflanken](switching-edges.md).
- Der Anfang zählt. Ohne gesetzte Anfangswerte beginnt der Lauf in Ruhe oder im Gleichstrom-Arbeitspunkt, und die Schaltung braucht Zeit zum Einschwingen. Zum eingeschwungenen Zustand siehe [eingeschwungener Zustand](steady-state.md).
- Die Toleranz begrenzt den Fehler eines Schritts. Über lange Läufe summieren sich kleine Fehler; ein kleinerer größter Schritt hilft.

## Quellen

- J. Vlach, K. Singhal: Computer Methods for Circuit Analysis and Design, 2nd ed., Van Nostrand Reinhold 1994, ch. 13
- E. Hairer, G. Wanner: Solving Ordinary Differential Equations II, 2nd ed., Springer 1996
