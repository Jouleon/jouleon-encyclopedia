# Nichtlineare Gleichungen lösen

> Hängt ein Wert vom Ergebnis selbst ab, gibt es keine direkte Lösung. Jouleon beginnt mit einer Schätzung und verbessert sie, bis der Restfehler klein ist: mit dem Newton-Verfahren oder indem es die Rechnung mit dem letzten Ergebnis wiederholt.

## Was berechnet wird

Lösungen von Gleichungen, deren Koeffizienten von der Lösung abhängen: Eisen im Magnetfeld, Transistormodelle, der eingeschwungene Zustand eines Wandlers und Verluste, die von der Temperatur abhängen.

## Wie gerechnet wird

**Newton-Verfahren.** F(x) ist der Fehler einer Schätzung x. In ihrer Nähe wird F durch seine Tangente ersetzt, und deren Nullstelle ist die nächste Schätzung. J enthält die Ableitungen von F:

```
J(x) · Δx = −F(x)        x → x + λ · Δx
```

Jeder Durchgang ist ein [lineares Gleichungssystem](solver-linear.md). Nahe der Lösung verdoppelt sich die Zahl der richtigen Stellen ungefähr mit jedem Durchgang. Verkleinert ein voller Schritt (λ = 1) den Fehler nicht, wird ein Teil davon versucht, zum Beispiel die Hälfte.

Jouleon nutzt es für

- das Magnetfeld mit B-H-Kurve, siehe [Magnetfeld](field-magnetic.md),
- die MOSFET-Modelle der [realen Schaltflanken](switching-edges.md), in jedem Zeitschritt,
- den [eingeschwungenen Zustand](steady-state.md) (Shooting), wobei x der Zustand am Anfang einer Periode ist.

**Fixpunktiteration.** Die Verluste P hängen von der Sperrschichttemperatur T_j ab und T_j von den Verlusten. Das letzte Ergebnis wird einfach wieder eingesetzt. Z steht für das Wärmenetz:

```
T_j → T_a + Z · P(T_j)
```

Sie endet, wenn sich die Temperaturen um weniger als 0,000001 K ändern. Bei mehreren Bauteilen helfen die früheren Durchgänge, den Weg abzukürzen (Anderson-Beschleunigung). Die Schleife konvergiert nur, wenn der Kühlkörper mehr zusätzliche Wärme abführt, als die Verluste bringen, siehe [Sperrschichttemperatur](junction-temperature.md).

**Kennlinien aus Geraden.** Eine sättigende Spule folgt einer Tabelle mit Geraden zwischen den Punkten. Auf einer Geraden ist die Schaltung linear. Jouleon löst mit einer Geraden, prüft, ob das Ergebnis auf ihr liegt, und geht sonst zur nächsten weiter, siehe [nichtlineare L und C](nonlinear-lc.md).

## Annahmen und Grenzen

- Beide Verfahren haben eine Grenze für die Zahl der Durchgänge. Ist sie erreicht, meldet Jouleon einen Fehler und nicht die letzte Schätzung.
- Ein nichtlineares Problem kann mehrere Lösungen haben. Gefunden wird die, zu der der Startpunkt führt.

## Quellen

- C. T. Kelley: Iterative Methods for Linear and Nonlinear Equations, SIAM 1995
- P. Deuflhard: Newton Methods for Nonlinear Problems, Springer 2004
- H. F. Walker, P. Ni: Anderson Acceleration for Fixed-Point Iterations, SIAM J. Numer. Anal. 49, 2011
- J. Katzenelson: An algorithm for solving nonlinear resistor networks, Bell Syst. Tech. J. 44(8), 1965
