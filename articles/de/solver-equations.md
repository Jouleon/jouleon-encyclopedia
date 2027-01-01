# Vom Schaltplan zum Gleichungssystem

> Die Knotenregel an jedem Knoten und eine Gleichung für jede Spannungsquelle und jede Spule ergeben ein Gleichungssystem für die ganze Schaltung. Jedes Bauteil trägt seine wenigen Einträge zur Matrix bei.

## Was berechnet wird

Die Matrix A und die rechte Seite b, deren Lösung x alle Knotenspannungen und die Ströme der Quellen, Spulen und Transformatorwicklungen enthält.

## Wie gerechnet wird

Jouleon nutzt die modifizierte Knotenanalyse. Ein Knoten ist Masse mit 0 V. Jeder andere Knoten ergibt eine Gleichung: Die Summe der Ströme, die ihn verlassen, ist null. Ein Widerstand zwischen den Knoten a und b trägt den Strom

```
i = (v_a − v_b) / R
```

bei und damit vier Einträge ±1/R. Der Strom einer Spannungsquelle folgt nicht aus ihrer Spannung. Er wird eine weitere Unbekannte, und die Quelle bringt die Gleichung mit, die ihre Spannung festlegt.

**Beispiel.** Eine Quelle V_s an Knoten 1, R_1 von Knoten 1 zu Knoten 2, R_2 von Knoten 2 nach Masse. G = 1/R, und i ist der Strom, der von Knoten 1 in die Quelle fließt:

```
|  G_1     −G_1      1 |   | v_1 |   |  0  |     Knoten 1
| −G_1   G_1+G_2     0 | · | v_2 | = |  0  |     Knoten 2
|   1       0        0 |   |  i  |   | V_s |     Quelle
```

Mit V_s = 10 V, R_1 = 2 Ω und R_2 = 3 Ω ist die Lösung v_1 = 10 V, v_2 = 6 V und i = −2 A. Das Minus bedeutet, dass die Quelle Leistung abgibt.

**Weitere Bauteile**

- **Kondensator:** im Gleichstrom-Arbeitspunkt offen, im [Bode-Diagramm](ac-analysis.md) ein Leitwert jωC und über der Zeit in jedem Schritt ein Leitwert mit einer Stromquelle, siehe [Integration über der Zeit](solver-integration.md).
- **Spule und Transformatorwicklung:** Ihr Strom ist eine Unbekannte wie bei einer Spannungsquelle. Gekoppelte Wicklungen hängen über die Induktivitätsmatrix zusammen.
- **Schalter, Diode, IGBT, Thyristor:** ein Widerstand, der vom Zustand abhängt, mit einer Flussspannung, wo das Bauteil eine hat, siehe [Schalter und Dioden](solver-events.md).
- **Idealer Operationsverstärker:** Sein Ausgangsstrom ist eine Unbekannte, und seine Gleichung setzt beide Eingangsspannungen gleich.

Das Wärmenetz entsteht auf dieselbe Weise: Temperaturen treten an die Stelle der Spannungen und Wärmeströme an die der Ströme, siehe [Wärmenetz](thermal-network.md).

## Annahmen und Grenzen

- Leitungen zwischen Bauteilen sind ideal. Eine Streuinduktivität wirkt nur, wenn sie gezeichnet oder eingegeben ist.
- Eine Masche aus idealen Spannungsquellen oder ein Knoten ohne Weg nach Masse hat keine eindeutige Lösung. Jouleon meldet das als Fehler.
- Große Netze haben eine fast leere Matrix, weil jedes Bauteil nur wenige Knoten berührt. Gespeichert werden nur die vorhandenen Einträge, siehe [lineare Gleichungssysteme lösen](solver-linear.md).

## Quellen

- C. W. Ho, A. E. Ruehli, P. A. Brennan: The modified nodal approach to network analysis, IEEE Trans. Circuits Syst. 22(6), 1975
- J. Vlach, K. Singhal: Computer Methods for Circuit Analysis and Design, 2nd ed., Van Nostrand Reinhold 1994, ch. 4
