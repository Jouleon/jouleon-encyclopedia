# Der Rechenkern: was bei einem Lauf passiert

> Der Rechenkern prüft zuerst die Schaltung und nummeriert ihre Unbekannten. Dann geht er Schritt für Schritt vor: Länge wählen, Gleichungssystem lösen, Fehler prüfen, Schaltzeitpunkte suchen. Am Ende macht er aus den Zeitverläufen Verluste und Temperaturen.

## Was berechnet wird

Dieser Artikel folgt einem Lauf durch den Rechenkern jouleon-core, von der gezeichneten Schaltung bis zum Verlust eines Bauteils. Der Kern rechnet nur. Er liest keine Dateien, hat keinen Netzzugang und keine Oberfläche, und dieselbe Version liefert für dieselbe Eingabe dasselbe Ergebnis.

## Wie gerechnet wird

**1. Vorbereitung**

- Aus dem Schaltplan wird eine Liste von Elementen mit ihren Knoten. Ungültige Werte, fehlende Masse und unmögliche Verbindungen werden hier gemeldet.
- Jede Knotenspannung und jeder Strom einer Quelle, Spule oder Wicklung bekommt seine Nummer im Vektor der Unbekannten, siehe [vom Schaltplan zum Gleichungssystem](solver-equations.md).
- Der Startzustand ist null, vom Nutzer gesetzt oder der [Gleichstrom-Arbeitspunkt](dc-operating-point.md).

**2. Hauptschleife.** x enthält die Kondensatorspannungen und Spulenströme, h ist die Schrittweite:

```
solange t < t_stop:
    t1 = min(t + h, nächste Gate-Flanke, Ende der Periode)
    löse A(h, Schaltzustände) · s = b(x, Quellen)
    r  = größter Fehler / erlaubter Fehler
    wenn r > 1:
        h verkürzen, Schritt wiederholen
    sonst, wenn eine Diode vor t1 ihren Zustand wechselt:
        Schritt bis zu diesem Zeitpunkt wiederholen
    sonst:
        annehmen: t = t1, Werte speichern
        bei Gate-Flanke oder Diodenwechsel:
            neue Schaltzustände bestimmen
            mit festgehaltenem x noch einmal lösen
        nächstes h aus r wählen
```

**3. Schrittweite.** Aus dem Fehlerverhältnis r folgt ein Faktor für den nächsten Schritt. p ist die Ordnung der Fehlerschätzung, 2 bei der Trapezregel:

```
Faktor = 0,9 · r^(−1/(p+1)),   begrenzt auf 0,2 … 2
```

Schrittweiten sind nicht beliebig. Sie kommen aus der Stufung h_max, h_max/√2, h_max/2, h_max/(2·√2) und so weiter. So kehren dieselben Matrizen wieder, und ihre Zerlegung lässt sich wiederverwenden, siehe [LU-Zerlegung im Detail](kernel-lu.md).

**4. Eingeschwungener Zustand.** In den Modi Schaltend und Shooting wiederholt eine äußere Schleife ganze Perioden, bis Anfang und Ende übereinstimmen, siehe [eingeschwungener Zustand](steady-state.md).

**5. Verluste.** Aus den Zeitverläufen des Mittelungsfensters folgen die Durchlassverluste durch Integration und die Schaltverluste aus Strom und Spannung an jeder Flanke, siehe [Verluste aus Zeitverläufen](losses-from-waveforms.md).

**6. Temperatur.** Gibt es ein Wärmemodell, ergeben die Verluste neue Sperrschichttemperaturen, diese neue Durchlasswerte, und die Schritte 2 bis 5 beginnen von vorn, bis sich nichts mehr ändert, siehe [Sperrschichttemperatur](junction-temperature.md).

## Annahmen und Grenzen

- Ein Lauf nutzt einen Prozessorkern, weil jeder Schritt das Ergebnis des vorigen braucht. Unabhängige Läufe, etwa die Punkte eines Sweeps, verteilt die App auf mehrere Kerne.
- Ein Schritt, der kürzer würde als ein Milliardstel von h_max, ist ein Fehler. Meist enthält die Schaltung dann etwas, das keine echte Schaltung tut, etwa einen Schalter, der einen Kondensator kurzschließt.
- Nach 20 Millionen Schritten endet der Lauf mit einer Fehlermeldung.

## Quellen

- Quellcode der Hauptschleife: <https://github.com/jouleon/jouleon-core/blob/main/src/circuit/switching.rs>
- E. Hairer, S. P. Nørsett, G. Wanner: Solving Ordinary Differential Equations I, 2nd ed., Springer 1993, ch. II.4 (Schrittweitensteuerung)
