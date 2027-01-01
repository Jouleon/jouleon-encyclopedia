# 2D-Feldlösung: das Verfahren

> Der Querschnitt wird in kleine Dreiecke geteilt. Auf jedem Dreieck beschreibt eine einfache Funktion das Feld, und ein großes Gleichungssystem verbindet sie. Je feiner das Netz, desto näher liegt das Ergebnis an der exakten Lösung.

## Was berechnet wird

Felder, Widerstände, Induktivitäten, Kapazitäten, Verluste und Temperaturen eines Querschnitts, entweder eben (lange Leiter) oder als Rotationskörper um eine Achse.

## Wie gerechnet wird

- **Geometrie:** Formen mit Materialien, gezeichnet, aus einer Vorlage oder aus einer DXF- oder Gmsh-Datei.
- **Netz:** eine Delaunay-Triangulierung, die allen Kanten folgt, mit einer Grenze für den kleinsten Winkel. Wo sich ein Feld schnell ändert, zum Beispiel in der Haut eines Leiters, müssen die Dreiecke klein sein.
- **Gleichungen:** Das Potenzial ist auf jedem Dreieck linear (Finite-Elemente-Methode erster Ordnung). Feldstärke und Flussdichte sind darauf konstant.
- **Lösung:** Das Gleichungssystem wird direkt zerlegt. Jede Lösung muss danach eine Prüfung des Restfehlers bestehen, siehe [lineare Gleichungssysteme lösen](solver-linear.md).

```
K · u = b
```

u ist das Potenzial an allen Ecken, K enthält Geometrie und Material, b die Quellen.

Integrale Werte wie Widerstand und Induktivität kommen aus der Energie oder dem Fluss und nicht aus dem Feld an einem Punkt. Sie sind deshalb viel genauer als das Feldbild (h ist die Größe der Dreiecke):

```
Fehler ∝ h²
```

Wie das innen abläuft, beschreibt [der Feldlöser im Detail](kernel-field.md). Was im Einzelnen gelöst wird: [Magnetfeld und Wirbelströme](field-magnetic.md), [Magnetfeld über der Zeit](field-transient.md), [elektrisches Feld und Strömungsfeld](field-electric.md) und [Temperaturfeld](field-thermal.md).

## Annahmen und Grenzen

- Zwei Dimensionen. Wickelköpfe, Ecken und Kreuzungen kommen nicht vor. Ebene Ergebnisse gelten je Meter Länge oder für eine angegebene Länge.
- An scharfen Ecken wächst der Feldwert mit jeder Verfeinerung. Lies dort kein Maximum ab.
- Der äußere Rand muss weit genug weg sein, sonst drückt er das Feld zusammen.
- Zur Kontrolle rechne mit einem feineren Netz noch einmal. Das Ergebnis sollte sich kaum ändern.

## Quellen

- J. Jin: The Finite Element Method in Electromagnetics, 3rd ed., Wiley 2014
- J. R. Shewchuk: Delaunay refinement algorithms for triangular mesh generation, Comput. Geom. 22, 2002
