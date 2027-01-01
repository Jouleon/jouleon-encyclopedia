# Der Feldlöser im Detail

> Jedes Dreieck ergibt eine kleine 3 × 3-Matrix, die aus seiner Form und seinem Material folgt. Alle werden in eine große Matrix addiert. Fortgesetztes Halbieren des Netzes liefert eine Reihenfolge, in der sich diese Matrix schnell zerlegen lässt.

## Was berechnet wird

Das Potenzial an jeder Ecke des Netzes, hier am Beispiel des Magnetfelds. Die anderen Felder von jouleon-fem2d nutzen dieselben Schritte mit anderen Materialien und Quellen.

## Wie gerechnet wird

**1. Schwache Form.** Für das Magnetfeld von Strömen senkrecht zur Ebene ist A das Vektorpotenzial, ν = 1/μ und J die Stromdichte:

```
−div(ν · grad A) = J
```

Die Gleichung wird nicht in jedem Punkt erfüllt, sondern im Mittel, gewichtet mit einer Funktion je Ecke. Eine solche Funktion ist an ihrer eigenen Ecke 1, an allen anderen 0 und dazwischen linear.

**2. Ein Dreieck.** Mit den Ecken (x_i, y_i) und der Fläche S ist der Gradient der Funktion von Ecke i konstant:

```
grad λ_i = (y_j − y_k,  x_k − x_j) / (2·S)
K_ij     = ν · S · (grad λ_i · grad λ_j)
b_i      = J · S / 3
```

Für ein rechtwinkliges Dreieck mit den Katheten 2 und 1 und ν = 1 ergibt das

```
    |  1,25  −0,25  −1 |
K = | −0,25   0,25   0 |
    | −1      0      1 |
```

Jede Zeile hat die Summe null, weil ein konstantes Potenzial kein Feld hat.

**3. Zusammensetzen.** Jeder Eintrag K_ij wird in der Zeile und Spalte seiner beiden Ecken addiert. Ecken ohne gemeinsames Dreieck haben dort eine Null. Eine Zeile hat deshalb nur etwa sieben Einträge, egal wie groß das Netz ist.

**4. Rand.** Wo das Potenzial vorgegeben ist, zum Beispiel A = 0 am äußeren Rand, ist die Ecke nicht mehr unbekannt, und ihr bekannter Anteil wandert auf die rechte Seite. Wo nichts vorgegeben ist, treffen die Feldlinien den Rand im rechten Winkel.

**5. Reihenfolge durch Halbieren.** Ein schmaler Streifen von Ecken teilt das Netz in zwei Hälften ohne direkte Verbindung. Jede Hälfte wird wieder geteilt, bis zu Gruppen von 8 Ecken. Die Hälften werden zuerst eliminiert, die Streifen zuletzt. Neue Einträge entstehen so nur innerhalb der Gruppen und Streifen.

**6. Zerlegung in Fronten.** Jede Gruppe und jeder Streifen wird zu einer kleinen vollen Matrix (Front). Ihre Ecken werden eliminiert, und der Rest für die Nachbarn geht an den nächstgrößeren Streifen:

```
| F_11  F_12 |        F_11 = L · D · Lᵀ
| F_21  F_22 |        Rest = F_22 − F_21 · F_11⁻¹ · F_12
```

Für n Ecken braucht das etwa n^1,5 Rechenschritte, eine volle Matrix bräuchte n³.

**7. Prüfung.** Die Lösung läuft durch ein Verfahren der konjugierten Gradienten, das K · u mit b vergleicht und Rundungsfehler korrigiert. Ist der verbleibende Fehler zu groß, gibt es eine Fehlermeldung und kein Bild.

Mit Wirbelströmen wird die Matrix komplex (K + j·ω·M), die Schritte bleiben gleich. Mit einer B-H-Kurve wiederholen sich die Schritte 2 bis 7 mit dem [Newton-Verfahren](solver-newton.md).

## Annahmen und Grenzen

- Lineare Funktionen ergeben auf jedem Dreieck ein konstantes Feld. Sprünge zwischen benachbarten Dreiecken im Bild zeigen, wie grob das Netz ist.
- Die Zerlegung hat eine Speichergrenze von 256 MB am Rechner und 48 MB auf dem Handy oder im Browser. Darüber übernimmt eine unvollständige Zerlegung mit mehr Durchgängen, siehe [lineare Gleichungssysteme lösen](solver-linear.md).
- Die allgemeinen Grenzen stehen unter [2D-Feldlösung](field-method.md).

## Quellen

- J. Jin: The Finite Element Method in Electromagnetics, 3rd ed., Wiley 2014, ch. 4
- A. George: Nested dissection of a regular finite element mesh, SIAM J. Numer. Anal. 10, 1973
- I. S. Duff, J. K. Reid: The multifrontal solution of indefinite sparse symmetric linear equations, ACM Trans. Math. Softw. 9, 1983
- Source code: <https://github.com/jouleon/jouleon-fem2d/blob/main/src/direct.rs>
