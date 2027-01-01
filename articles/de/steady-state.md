# Eingeschwungener Zustand: Schaltend und Shooting

> Im eingeschwungenen Zustand sieht jede Periode aus wie die davor. Jouleon findet ihn, indem es Periode für Periode simuliert, bis sich nichts mehr ändert, oder mit dem Newton-Verfahren, das den passenden Anfangszustand direkt sucht.

## Was berechnet wird

Eine Periode aller Spannungen und Ströme im eingeschwungenen Zustand eines Wandlers und daraus die [Verluste aus Zeitverläufen](losses-from-waveforms.md).

## Wie gerechnet wird

Der Zustand x enthält alle Kondensatorspannungen und Spulenströme. Die Simulation einer Periode macht aus dem Zustand x_0 am Anfang den Zustand Φ(x_0) am Ende. Im eingeschwungenen Zustand sind beide gleich:

```
Φ(x_0) = x_0
```

**Schaltend** (Modus 2): Eine Periode nach der anderen wird simuliert, bis die Änderung unter der Toleranz liegt und die Verluste gleich bleiben. Schaltungen mit wenig Dämpfung brauchen viele Perioden.

**Shooting** (Modus 3): Das Newton-Verfahren berechnet aus der Differenz einen besseren Anfangszustand. Die Matrix M sagt, wie das Ende der Periode auf den Anfang reagiert:

```
(M − 1) · Δx = −(Φ(x_0) − x_0)        x_0 → x_0 + Δx
```

M folgt aus der Schaltung zwischen den Schaltzeitpunkten. Meist reichen wenige Perioden, unabhängig von der Dämpfung. Führt ein Schritt nicht weiter, nimmt Jouleon kleinere Schritte oder simuliert einige Perioden dazwischen. Zum Verfahren siehe [nichtlineare Gleichungen lösen](solver-newton.md).

Mit einem Wärmemodell wird die Schaltung bei jeder neuen [Sperrschichttemperatur](junction-temperature.md) erneut gelöst.

## Annahmen und Grenzen

- Alle Gate-Signale und Quellen müssen sich mit derselben Periode wiederholen. Ein geschlossener Regelkreis hat keine solche Lösung und wird als [Zeitverlauf](transient.md) berechnet.
- Der [Zeitverlauf](transient.md) darunter arbeitet mit idealen Schaltern.
- Das Ergebnis ist ein eingeschwungener Zustand. Es sagt nicht, wie die Schaltung dorthin kommt und ob ein Regler sie stabil hält.

## Quellen

- T. J. Aprille, T. N. Trick: Steady-state analysis of nonlinear circuits with periodic inputs, Proc. IEEE 60(1), 1972
- K. S. Kundert, J. K. White, A. Sangiovanni-Vincentelli: Steady-State Methods for Simulating Analog and Microwave Circuits, Kluwer 1990, ch. 5
