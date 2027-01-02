# Lastprofil und Lebensdauer

> Der Arbeitspunkt folgt einem Lastprofil über Sekunden bis Stunden, und Verluste und Temperaturen werden in jedem Schritt ausgetauscht. Danach werden die Temperaturhübe gezählt und mit einem Lastwechselmodell in verbrauchte Lebensdauer umgerechnet.

## Was berechnet wird

Die Sperrschichttemperaturen über einem Lastprofil, die verlorene Energie, Anzahl und Größe der Temperaturzyklen und auf Wunsch der Anteil der Lebensdauer, den das Profil verbraucht.

## Wie gerechnet wird

**Temperatur.** In jedem Zeitschritt werden die Verluste beim Arbeitspunkt des Profils und der aktuellen Sperrschichttemperatur berechnet und gelten für den Schritt. Eine eigene Schaltung wird je Arbeitspunkt einmal simuliert und neu, wenn sich eine Temperatur um 20 K oder ein temperaturabhängiger Widerstand um 2 % geändert hat. Das Wärmenetz wird dann exakt weitergerechnet, siehe [Temperaturverlauf](temperature-course.md).

**Zyklen.** Das Rainflow-Verfahren zerlegt den Temperaturverlauf in ganze und halbe Zyklen mit einem Hub ΔT_j und einer mittleren Temperatur.

**Lebensdauer.** Ein Lastwechselmodell liefert für jeden Zyklus die Zyklenzahl N_f bis zum Ausfall. Zwei veröffentlichte Modelle stehen bereit: LESIT und Bayerer (CIPS 2008). LESIT mit der mittleren Temperatur T_m in Kelvin:

```
N_f = A · ΔT_j^α · exp(E_a / (k_B · T_m))
```

Das Modell von Bayerer berücksichtigt zusätzlich Heizdauer, Strom je Bonddraht, Spannungsklasse und Drahtdurchmesser.

**Summe nach Miner.** Jeder Zyklus verbraucht einen Teil der Lebensdauer:

```
D = Σ n_i / N_f,i
```

Bei D = 1 ist die Lebensdauer verbraucht. Das Profil lässt sich also 1/D-mal wiederholen.

## Annahmen und Grenzen

- Die veröffentlichten Koeffizienten wurden an bestimmte Modultechnologien und Bereiche angepasst. Zyklen außerhalb des Bereichs werden extrapoliert und im Ergebnis gezählt. Für ein echtes Produkt nimm die Kurven des Herstellers.
- Die Summe nach Miner kennt die Reihenfolge der Zyklen nicht.
- Das Ergebnis taugt gut zum Vergleich von Varianten. Als absolute Zahl von Jahren ist es sehr unsicher.
- Der ESR-Verlust des Ausgangskondensators ist nicht Teil des Profils.

## Quellen

- ASTM E1049-85: Standard Practices for Cycle Counting in Fatigue Analysis
- M. Held et al.: Fast power cycling test for IGBT modules in traction application, PEDS 1997
- R. Bayerer et al.: Model for power cycling lifetime of IGBT modules, CIPS 2008
