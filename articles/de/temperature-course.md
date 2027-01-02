# Temperaturverlauf

> Jeder Stromfluss und jede Schaltflanke erwärmt den Chip, und die Wärmekapazitäten bestimmen, wie schnell die Temperatur folgt. Zwischen zwei Zeitpunkten wird das Wärmenetz mit Exponentialfunktionen exakt gelöst.

## Was berechnet wird

Die Sperrschichttemperaturen und die Temperaturen von Widerständen, die das Netz heizen, über der Zeit einer Simulation: die Welligkeit innerhalb einer Schalt- oder Netzperiode, die Erwärmung nach dem Einschalten und die Erwärmung eines Netzes ganz ohne Halbleiter.

## Wie gerechnet wird

- In jedem Zeitschritt fließt der mittlere Durchlassverlust des Schritts in den Knoten des Bauteils.
- Ein Widerstand speist R · ∫ i² dt des Schritts in seinen Knoten ein.
- Jedes Schaltereignis bringt seine Energie in einem Augenblick ein. Ein Knoten mit der Wärmekapazität C steigt um ΔT = E/C.

Für ein Glied der thermischen Impedanz und einen Schritt der Länge h ist die Temperaturerhöhung θ:

```
θ(t + h) = θ(t) · exp(−h/τ) + R · P · (1 − exp(−h/τ))
```

Ein Netz mit mehreren Knoten wird in solche Glieder zerlegt. Bei konstanter Leistung im Schritt ist das Ergebnis für jede Schrittweite exakt.

Einschaltwiderstand, Flussspannung, Schaltenergien und ein Widerstand mit Temperaturkoeffizient werden in festen Abständen auf die aktuelle Temperatur gesetzt. Bei einer Schaltung im eingeschwungenen Zustand bleiben die Verläufe unverändert, und nur die Temperatur, die sich nach einer Periode wiederholt, wird berechnet.

Ein Netz, das nur Wärmequellen enthält, braucht keine Schaltung. Seine Erwärmungskurve wird direkt ab Umgebungstemperatur berechnet.

## Annahmen und Grenzen

- Die Verluste gelten mit der Temperatur am Anfang eines Aktualisierungsabstands. Der Abstand muss kurz gegen die thermischen Zeitkonstanten sein.
- Ein Knoten ohne Wärmekapazität folgt sofort. Seine Temperatur zeigt Stufen.
- Die Leistung einer gezeichneten Wärmequelle ist über der Zeit konstant.

## Quellen

- A. Wintrich et al.: Application Manual Power Semiconductors, 2nd ed., SEMIKRON 2015, section 5.2.2
- K. Ogata: Discrete-Time Control Systems, 2nd ed., Prentice Hall 1995, section 5-3
