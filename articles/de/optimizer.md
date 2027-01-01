# Parameterlauf und Optimierer

> Jeder Punkt ist eine vollständige Rechnung des Projekts. Ein Parameterlauf berechnet ein Gitter, der Optimierer sucht den besten Punkt mit möglichst wenigen Rechnungen. Grenzen wie die höchste Sperrschichttemperatur werden an jedem Punkt geprüft.

## Was berechnet wird

Verluste, Temperaturen und andere Ergebnisse über einem bis drei Parametern, der beste Parametersatz für ein Ziel und die Front der besten Kompromisse zwischen zwei Zielen.

## Wie gerechnet wird

**Parameterlauf.** Alle Kombinationen der gewählten Werte werden berechnet.

**Optimierer.** Bei einem Parameter wird das Intervall schrittweise verkleinert (goldener Schnitt und Parabel nach Brent). Bei zwei bis vier Parametern bewegt das Verfahren von Nelder und Mead einen Simplex aus Punkten zum Minimum. Ganze Zahlen, etwa Windungen oder parallele Bauteile, werden einzeln durchprobiert.

**Grenzen** haben die Form g ≤ 0, zum Beispiel:

```
g = T_j − T_j,max
```

Ein Punkt, der eine Grenze verletzt, wird verworfen oder bekommt einen Aufschlag, der mit dem Quadrat der Verletzung wächst.

**Pareto-Front.** Von allen berechneten Punkten bleiben die übrig, zu denen es keinen gibt, der in beiden Zielen zugleich besser ist.

Dauert eine einzelne Rechnung lange, kann ein Ersatzmodell die Punkte auswählen, siehe [Ersatzmodell](surrogate.md).

## Annahmen und Grenzen

- Die Verfahren finden ein lokales Minimum. Mach zuerst einen Parameterlauf, um zu sehen, ob es mehrere gibt.
- Das Ergebnis ist der beste Punkt für das Modell. Was das Modell nicht kennt, etwa Kosten oder Geräusch, zählt nicht.
- Ein Punkt, dessen Rechnung scheitert, wird übersprungen und aufgeführt.

## Quellen

- J. C. Lagarias, J. A. Reeds, M. H. Wright, P. E. Wright: Convergence properties of the Nelder–Mead simplex method in low dimensions, SIAM J. Optim. 9, 1998
- R. P. Brent: Algorithms for Minimization without Derivatives, Prentice-Hall 1973
