# Thyristorgleichrichter und Zündwinkel

> Ein Thyristor wird wie eine Diode simuliert, die zum Einschalten einen Gate-Puls braucht. Er schaltet aus, wenn sein Strom endet. Der Zündwinkel zählt ab dem Augenblick, in dem eine Diode zu leiten begänne.

## Was berechnet wird

Die Zeitverläufe netzgeführter Stromrichter, die mittlere Ausgangsspannung zu einem Zündwinkel und ob die Zeit zwischen Abschalten und wiederkehrender Vorwärtsspannung reicht.

## Wie gerechnet wird

Der Thyristor schaltet ein, wenn ein Gate-Puls auf eine Vorwärtsspannung trifft. Er bleibt ohne Puls eingeschaltet, bis sein Strom null wird.

Mit glattem, nicht lückendem Gleichstrom I_d sind die mittleren Ausgangsspannungen der einphasigen und der dreiphasigen Brücke:

```
einphasige Brücke:    V_d = (2·V̂/π) · cos α − (2/π)·ω·L_s·I_d
dreiphasige Brücke:   V_d = (3·V̂_LL/π) · cos α − (3/π)·ω·L_s·I_d
```

V̂ ist der Scheitelwert der Netzspannung, V̂_LL der zwischen zwei Leitern, L_s die Induktivität des Netzes. Der zweite Term ist der Spannungsverlust durch die Kommutierung. Die Simulation nutzt diese Formeln nicht; sie sind eine gute Kontrolle.

**Freiwerdezeit.** Nach dem Stromnulldurchgang braucht der Thyristor die Zeit t_q aus dem Datenblatt, bevor er wieder sperren kann. Jouleon vergleicht sie mit der Zeit, die die Schaltung lässt.

## Annahmen und Grenzen

- Eine zu kurze Schonzeit wird gemeldet. Der simulierte Thyristor schaltet deshalb nicht von selbst wieder ein.
- Keine Grenzen für di/dt und dv/dt, kein Gate-Strom.
- In einer dreiphasigen Brücke sollten die Pulse länger als 60° sein, damit zwei Thyristoren gemeinsam starten können.

## Quellen

- N. Mohan, T. M. Undeland, W. P. Robbins: Power Electronics, 3rd ed., Wiley 2003, ch. 6
