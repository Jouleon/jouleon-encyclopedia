# Ausgangskondensator: Welligkeit und Verlust

> Der Kondensator führt den Wechselanteil des Stroms, der den Ausgang speist. Sein Effektivwert mit dem Serienwiderstand ergibt den Verlust, die Ladung je Periode die Spannungswelligkeit.

## Was berechnet wird

Effektivstrom, Verlust im Serienwiderstand (ESR) und Spannungswelligkeit des Ausgangskondensators sowie die Kapazität für eine gewünschte Welligkeit.

## Wie gerechnet wird

Für Tiefsetzsteller, Gegentaktwandler und Vollbrücke (ohne Streuung) sowie Hochsetzsteller und Sperrwandler:

```
buck:                     I_C,rms = ΔI / √12
push-pull, full bridge:   I_C,rms = ΔI / √12       (without leakage)
boost, flyback:           I_C,rms = √(I_R,rms² − I_out²)
P_C = I_C,rms² · ESR
```

I_R ist der Strom des Gleichrichters. In einem simulierten Modus kommt der Effektivwert aus dem berechneten Verlauf.

Die Spannungswelligkeit folgt aus der Ladung, die in einer Periode hinein- und herausfließt. In den einfachen Fällen ist das:

```
buck:                     ΔV = ΔI / (8 · f_sw · C)
push-pull, full bridge:   ΔV = ΔI / (16 · f_sw · C)
boost, flyback:           ΔV = I_out · D / (f_sw · C)
```

Die letzte Zeile gilt im nicht lückenden Betrieb, solange der Gleichrichterstrom nicht unter I_out fällt (Sperrwandler: ohne Streuung).

Jouleon berechnet die Ladung aus der genauen Stromform. Deshalb sind auch der lückende Betrieb und die Streuinduktivität der Vollbrücke abgedeckt.

## Annahmen und Grenzen

- Der Laststrom ist konstant, die ganze Welligkeit fließt also durch den Kondensator.
- Die einfachen Formeln gelten für einen idealen Kondensator. Die Induktivität des Kondensators ist nicht enthalten.
- Der ESR ist ein fester Wert. Bei Elektrolytkondensatoren hängt er stark von Temperatur und Frequenz ab.
- Der Verlust hat kein Wärmemodell und keine Temperatur.

## Quellen

- R. W. Erickson, D. Maksimović: Fundamentals of Power Electronics, 3rd ed., Springer 2020, ch. 2 and app. A
