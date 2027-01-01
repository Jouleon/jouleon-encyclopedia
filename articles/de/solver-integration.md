# Integration über der Zeit

> In jedem Zeitschritt wird aus einem Kondensator oder einer Spule ein Widerstand mit einer Quelle. Die Schaltung wird dann wie eine Gleichstromschaltung gelöst. Eine Fehlerschätzung bestimmt die Länge des nächsten Schritts.

## Was berechnet wird

Der Zustand der Schaltung zur Zeit t + h aus dem zur Zeit t. Der Zustand enthält alle Kondensatorspannungen und Spulenströme.

## Wie gerechnet wird

**Trapezregel.** Für die Ableitung im Schritt wird der Mittelwert aus Anfang und Ende genommen. Aus einem Kondensator wird ein Leitwert 2C/h mit einer Stromquelle, deren Wert vom letzten Punkt bekannt ist:

```
i(t+h) = (2·C/h) · (v(t+h) − v(t)) − i(t)
```

Eine Spule folgt auf dieselbe Weise mit 2L/h:

```
v(t+h) = (2·L/h) · (i(t+h) − i(t)) − v(t)
```

So ist jeder Schritt ein [lineares Gleichungssystem](solver-linear.md). Die Regel bringt keine künstliche Dämpfung: Ein idealer Schwingkreis schwingt weiter.

**Fehler und Schrittweite.** Der Fehler eines Schritts folgt aus der dritten Ableitung jedes Zustands, die aus den letzten Punkten geschätzt wird:

```
Fehler ≈ h³/12 · |x‴|  ≤  abs_tol + rel_tol · max|x|
```

Überschreitet ein Zustand die Grenze, wird der Schritt kürzer wiederholt. Liegen alle deutlich darunter, wird der nächste Schritt länger, höchstens doppelt so lang. Im ersten Schritt nach einem Schaltzeitpunkt gibt es noch keine früheren Punkte. Deshalb wird er zusätzlich in zwei Hälften gerechnet und beides verglichen.

**Sonderfälle**

- **Schaltungen ohne Schalter und ohne nichtlineare L oder C**, deren Quellen konstant oder sinusförmig sind, nutzen ein Verfahren vierter Ordnung (SDIRK4), wo der Fehler den Schritt begrenzt. Es braucht für hohe Genauigkeit viel weniger Schritte.
- **Spulen ohne leitenden Weg**, zum Beispiel eine Transformatorwicklung, deren Diode sperrt, würden die Trapezregel von Schritt zu Schritt schwingen lassen. Dort gilt das rückwärtige Euler-Verfahren, das dies dämpft.
- **Reale Schaltflanken** mit ihren MOSFET-Modellen nutzen TR-BDF2, siehe [reale Schaltflanken](switching-edges.md).
- **Magnetfelder über der Zeit** nutzen das rückwärtige Euler-Verfahren, siehe [Magnetfeld über der Zeit](field-transient.md).

Wie die Schritte aufeinander folgen, beschreibt [der Rechenkern](kernel-circuit.md).

## Annahmen und Grenzen

- Die Toleranz begrenzt den Fehler eines Schritts, nicht den des ganzen Laufs. Bei vielen Schritten summieren sich die Fehler, vor allem in Schaltungen, die schwach gedämpft schwingen.
- Der größte Schritt sollte die schnellste Schwingung auflösen, die du sehen willst, als Faustregel mit mindestens 20 Schritten je Periode.
- Zwischen zwei Punkten wird für die Diagramme interpoliert.

## Quellen

- J. Vlach, K. Singhal: Computer Methods for Circuit Analysis and Design, 2nd ed., Van Nostrand Reinhold 1994, ch. 13
- E. Hairer, G. Wanner: Solving Ordinary Differential Equations II, 2nd ed., Springer 1996, ch. IV
