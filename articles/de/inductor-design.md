# Spulenrechner

> Kern und Luftspalt bilden einen magnetischen Widerstand, und mit der Windungszahl ergibt er die Induktivität. Aus dem Strom folgen Flussdichte, Kernverlust, Wicklungsverlust und die Erwärmung der ganzen Spule.

## Was berechnet wird

Induktivität, Flussdichte, Verluste und Temperatur einer Spule aus Kern, Material und Wicklung sowie ein Vorschlag für Windungszahl und Luftspalt zu einer gewünschten Induktivität.

## Wie gerechnet wird

Mit der magnetischen Weglänge l_e, dem Luftspalt l_g, dem Querschnitt A_e und der Permeabilität µ_r:

```
R_core = (l_e − l_g) / (µ0 · µ_r · A_e)
R_gap = l_g / (µ0 · F · A_e)
L = N² / (R_core + R_gap)
```

Am Luftspalt weitet sich das Feld auf. Der Faktor F nach McLyman vergrößert dort den Querschnitt, mit der Fensterhöhe G:

```
F = 1 + (l_g / √A_e) · ln(2 · G / l_g)
```

**Pulverkerne.** Ihre Permeabilität fällt mit dem Feld. Jouleon löst dann das Feld für jeden Strom und gibt auch die Induktivität beim Gleichstrom an.

**Verluste** wie im Artikel [Spulenverluste](inductor-losses.md). Hat das Material Daten dafür, hängt der Kernverlust auch vom Gleichfeld und von der Temperatur ab.

**Temperatur** aus der Oberfläche A_t des bewickelten Kerns, in W und m²:

```
ΔT = 0,2235 · (P / A_t)^0,826
```

Die Verluste werden bei dieser Temperatur berechnet, und beides wird wiederholt, bis es zusammenpasst.

## Annahmen und Grenzen

- Die Temperaturformel ist ein Erfahrungswert für freie Konvektion in ruhender Luft. Montage auf einem Kühlkörper oder ein Lüfter ändert viel.
- Der Faktor F gilt für einen Luftspalt in einem Schenkel mit Fenster daneben, nicht für einen Ringkern.
- Die Verluste in Windungen nahe am Luftspalt sind in der Formel von Dowell nicht enthalten. Eine [2D-Feldlösung](field-magnetic.md) erfasst sie.
- Hysterese ist nur als Verlust enthalten, nicht in der Induktivität.

## Quellen

- R. W. Erickson, D. Maksimović: Fundamentals of Power Electronics, 3rd ed., Springer 2020, chapter on basic magnetics theory
- C. W. T. McLyman: Transformer and Inductor Design Handbook, 3rd ed., Marcel Dekker 2004, ch. 8
