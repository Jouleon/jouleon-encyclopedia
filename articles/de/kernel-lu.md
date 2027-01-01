# LU-Zerlegung im Detail

> Die LU-Zerlegung ist ein Gauß-Verfahren, das sich seine Schritte merkt. Der Rechenkern berechnet sie Spalte für Spalte, fasst nur Einträge ungleich null an und verwendet fertige Zerlegungen wieder, solange Schrittweite und Schaltzustände wiederkehren.

## Was berechnet wird

Die Faktoren L und U der Schaltungsmatrix A und damit die Lösung von A · x = b für jeden Zeitschritt.

## Wie gerechnet wird

**Ein kleines Beispiel**

```
    | 2  1  0 |       | 1    0    0 |       | 2  1    0   |
A = | 1  3  1 |   L = | 0,5  1    0 |   U = | 0  2,5  1   |
    | 0  1  2 |       | 0    0,4  1 |       | 0  0    1,6 |
```

In L stehen die Faktoren, mit denen eine Zeile von einer anderen abgezogen wurde: 0,5 = 1/2 und 0,4 = 1/2,5. Für b = (4, 10, 8) folgt die Lösung in zwei Durchgängen:

```
vorwärts   L · y = b:   y_1 = 4
                        y_2 = 10 − 0,5·4  = 8
                        y_3 = 8 − 0,4·8   = 4,8
rückwärts  U · x = y:   x_3 = 4,8/1,6     = 3
                        x_2 = (8 − 1·3)/2,5 = 2
                        x_1 = (4 − 1·2)/2 = 1
```

Die Zerlegung ist der teure Teil. Beide Durchgänge zusammen kosten wenig, und mehr braucht es für ein neues b nicht.

**Eine Spalte einer dünn besetzten Matrix.** Spalte k von L und U hängt nur von den Spalten davor ab:

```
x = Spalte k von A
für jede fertige Spalte s, die x erreicht, der Reihe nach:
    x = x − x_s · L(:, s)
U(1…k, k) = x(1…k)
L(unter k, k) = x(unter k) / Pivot
```

Welche Spalten erreicht werden, folgt allein aus den Plätzen der Einträge. Eine Tiefensuche findet sie vorab, deshalb kosten die Nullen keine Zeit.

**Wahl des Pivots.** Durch das Pivot wird geteilt. Ein winziges würde Rundungsfehler vergrößern. Der Kern nimmt den Eintrag auf der Diagonale, wenn er mindestens ein Zehntel des größten Betrags der Spalte hat, weil die Matrix so dünn besetzt bleibt. Sonst nimmt er den größten Eintrag. Ist selbst der praktisch null, ist die Matrix singulär, und der Lauf bricht ab.

**Reihenfolge der Unbekannten.** Beim Eliminieren entstehen neue Einträge. Die Unbekannte mit den wenigsten Verbindungen kommt zuerst dran (kleinster Grad). Diese Reihenfolge wird für eine Schaltung nur einmal bestimmt, weil die Plätze der Einträge gleich bleiben.

**Was wiederverwendet wird**

- **Gleiche Schrittweite und Schaltzustände:** die gespeicherte Zerlegung. Bis zu 64 Kombinationen werden aufgehoben.
- **Gleiche Schaltzustände, andere Länge,** zum Beispiel ein Schritt, der an einem Diodenwechsel endet: Die neuen Werte kommen in das alte Muster mit der alten Reihenfolge der Pivots. Jedes Pivot wird neu geprüft, und fällt eines durch, beginnt die Zerlegung von vorn.
- **Ein System, das sehr oft wiederkehrt,** in einer linearen Schaltung: Die Lösung wird einmal für jeden Eingangswert allein berechnet. Von da an ist ein Schritt nur noch eine Multiplikation dieser Matrix mit dem Zustand und den Quellen.

## Annahmen und Grenzen

- Unter 8 Unbekannten wird die Matrix als voll behandelt, weil die Suche nach Nullen mehr kosten als sparen würde.
- Vor der Zerlegung werden Zeilen und Spalten mit Zweierpotenzen skaliert, siehe [lineare Gleichungssysteme lösen](solver-linear.md).
- Die Lösung wird nicht durch eine weitere Iteration nachgebessert. Die Genauigkeit kommt aus der Skalierung und den Pivots.

## Quellen

- J. R. Gilbert, T. Peierls: Sparse partial pivoting in time proportional to arithmetic operations, SIAM J. Sci. Stat. Comput. 9(5), 1988
- T. A. Davis, E. Palamadai Natarajan: Algorithm 907: KLU, ACM Trans. Math. Softw. 37(3), 2010
- A. George, J. W. H. Liu: The evolution of the minimum degree ordering algorithm, SIAM Rev. 31(1), 1989
- L. O. Chua, P.-M. Lin: Computer-Aided Analysis of Electronic Circuits, Prentice-Hall 1975, ch. 8 and 10
- Source code: <https://github.com/jouleon/jouleon-core/blob/main/src/circuit/sparse.rs>
