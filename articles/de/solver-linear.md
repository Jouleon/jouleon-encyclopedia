# Lineare Gleichungssysteme lösen

> Jede Rechnung endet in linearen Gleichungssystemen. Jouleon zerlegt die Matrix in zwei Dreiecksmatrizen, mit denen die Lösung Zeile für Zeile folgt. Die Zerlegung wird aufgehoben, deshalb kostet ein System mit derselben Matrix später nur noch wenig.

## Was berechnet wird

Die Lösung x von A · x = b, für Schaltungen mit wenigen bis einigen tausend Unbekannten und für 2D-Felder mit bis zu vielen hunderttausend.

## Wie gerechnet wird

**Schaltungen: LU-Zerlegung**

```
P · A · Q = L · U        L · y = P · b        U · z = y        x = Q · z
```

L hat nur Einträge auf und unter der Diagonale, U nur auf und über ihr. P und Q ändern die Reihenfolge der Zeilen und Spalten.

- **Skalierung.** Die Matrix mischt Leitwerte, Widerstände und reine Zahlen. Zeilen und Spalten werden zuerst mit Zweierpotenzen multipliziert, damit alle Einträge ähnlich groß sind. Das bringt keinen Rundungsfehler.
- **Kleine Systeme** unter 8 Unbekannten werden als volle Matrix zerlegt. Der größte Eintrag einer Spalte wird ihr Pivot.
- **Größere Systeme** werden als dünn besetzte Matrix zerlegt. Die Reihenfolge der Unbekannten wird so gewählt, dass wenige neue Einträge entstehen (kleinster Grad). Dann werden L und U Spalte für Spalte berechnet (Gilbert und Peierls), und nur Einträge ungleich null kosten Zeit.
- **Wiederverwendung.** Die Matrix eines Zeitschritts hängt nur von der Schrittweite und den Zuständen der Schalter ab. Jouleon hebt die Zerlegungen dieser Kombinationen auf und nimmt die Schrittweiten aus einer festen Stufung, damit sie wieder vorkommen.

**2D-Felder: LDLᵀ-Zerlegung**

```
K = L · D · Lᵀ
```

Die Matrix des Feldes ist symmetrisch, deshalb genügt ein Faktor. Das Netz wird immer wieder halbiert (Nested Dissection), und die Schnitte kommen zuletzt an die Reihe. So bleibt der Faktor klein. Mit ihm beginnt ein Verfahren der konjugierten Gradienten, das die Rundungsfehler beseitigt. Es endet meist nach ein bis drei Durchgängen, wenn der Restfehler unter einem festen Bruchteil der rechten Seite liegt.

Passt die Zerlegung nicht in den dafür vorgesehenen Speicher, tritt eine unvollständige an ihre Stelle. Dann braucht das Verfahren mehr Durchgänge und erreicht dieselbe Toleranz.

Mehr zu beiden: [LU-Zerlegung im Detail](kernel-lu.md) und [der Feldlöser im Detail](kernel-field.md).

## Annahmen und Grenzen

- Gerechnet wird mit etwa 16 Stellen (doppelte Genauigkeit). Sehr verschiedene Werte in einer Schaltung, etwa 1 µΩ neben 1 GΩ, kosten einen Teil davon.
- Ist ein Pivot praktisch null, hat das System keine eindeutige Lösung. Jouleon bricht mit einer Fehlermeldung ab und gibt kein Ergebnis aus.
- Die Zeit für ein Feld wächst etwas schneller als die Zahl der Dreiecke.

## Quellen

- G. H. Golub, C. F. Van Loan: Matrix Computations, 4th ed., Johns Hopkins 2013, ch. 3
- J. R. Gilbert, T. Peierls: Sparse partial pivoting in time proportional to arithmetic operations, SIAM J. Sci. Stat. Comput. 9(5), 1988
- T. A. Davis, E. Palamadai Natarajan: Algorithm 907: KLU, ACM Trans. Math. Softw. 37(3), 2010
- A. George: Nested dissection of a regular finite element mesh, SIAM J. Numer. Anal. 10, 1973
- J. W. H. Liu: The multifrontal method for sparse matrix solution, SIAM Rev. 34, 1992
