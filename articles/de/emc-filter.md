# EMV-Filter: Auslegung und Einfügedämpfung

> Aus der Störung ohne Filter und der Grenzwertlinie folgt die fehlende Dämpfung und daraus die Eckfrequenz eines LC-Filters. Das ergibt Startwerte für Drossel und Kondensatoren. Erst die Rechnung mit dem Filter in der Schaltung zeigt die wirkliche Wirkung.

## Was berechnet wird

Startwerte für Gleichtaktdrossel, X- und Y-Kondensatoren und Gegentaktspule, die Einfügedämpfung eines Filters und seine Ausgangsimpedanz.

## Wie gerechnet wird

**Fehlende Dämpfung.** Gleichtakt und Gegentakt können sich in einer Leitung addieren, deshalb muss jeder 6 dB unter dem Grenzwert bleiben, dazu kommt eine Reserve.

**Eckfrequenz.** Ein Filter mit n Stufen dämpft oberhalb seiner Eckfrequenz f_c mit 40 · n dB je Dekade. Die Gerade mit dieser Steigung, die die nötige Dämpfung gerade abdeckt, ergibt f_c.

**Bauteile** für Gleichtakt (cm) und Gegentakt (dm):

```
common mode:        L_cm · 2 · C_y = 1 / (2π · f_c,cm)²
differential mode:  L_dm · C_x = 1 / (2π · f_c,dm)²
```

C_y ist durch den Ableitstrom bei Netzfrequenz begrenzt. Die Streuinduktivität der Drossel zählt für den Gegentakt mit.

**Drossel.** Ihre Permeabilität fällt mit der Frequenz und bekommt einen verlustbehafteten Anteil. Jouleon nutzt die Kurven µ' und µ'' des gewählten Materials; die eingebauten sind Beispielwerte:

```
Z = ω · L · (µ'' + j·µ') / µ_i
```

**Einfügedämpfung** ist die Spannung an der Last ohne Filter geteilt durch die mit Filter, in dB, für gegebene Quell- und Lastimpedanz.

**Stabilität.** Ein Wandler mit konstanter Leistung verhält sich wie ein negativer Widerstand. Die Ausgangsimpedanz des Filters sollte unter V²/P bleiben.

**Abwägung.** Langsame Flanken stören weniger, verlieren aber mehr. Der Vergleich über Gate-Widerstand und Schaltfrequenz berechnet jeden Punkt vollständig.

## Annahmen und Grenzen

- Die Startwerte kennen keine Parasiten und keine Sättigung der Drossel.
- Kurven mit 50 Ω auf beiden Seiten taugen zum Vergleich mit Datenblättern. Ein echter Wandler hat andere Impedanzen.
- Ein Kondensator ohne Serieninduktivität filtert in der Rechnung noch bei Frequenzen, bei denen ein echter es nicht mehr tut.

## Quellen

- F.-Y. Shih, D. Y. Chen, Y.-P. Wu, Y.-T. Chen: A procedure for designing EMI filters for AC line applications, IEEE Trans. Power Electron. 11(1), 1996
- R. D. Middlebrook: Input filter considerations in design and application of switching regulators, IEEE IAS Annual Meeting 1976
- E. C. Snelling: Soft Ferrites, 2nd ed., Butterworths 1988
