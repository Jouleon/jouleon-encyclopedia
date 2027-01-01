# Regler auslegen

> Für einen Tief- oder Hochsetzsteller berechnet Jouleon das genaue Kleinsignalverhalten von einer Abtastung zur nächsten und sucht dann die PI- oder PID-Verstärkungen mit dem kleinsten Fehler nach einer Störung, unter allen, die die gewünschten Stabilitätsreserven einhalten.

## Was berechnet wird

Die Verstärkungen Kp, Ki und beim PID-Regler Kd eines digitalen Spannungsreglers, dazu Phasenreserve, Amplitudenreserve und Durchtrittsfrequenz.

## Wie gerechnet wird

Der Wandler wird von einem Abtastzeitpunkt zum nächsten beschrieben, mit Spulenstrom und Ausgangsspannung als Zustand x und dem Tastgrad d:

```
x[n+1] = Φ · x[n] + γ · d[n]
```

Φ und γ folgen exakt aus den beiden Schaltungen einer Periode. Nichts wird gemittelt. Die Rechenzeit fügt ganze Perioden hinzu.

Unter allen Verstärkungen, die die Reserven an jedem angegebenen Arbeitspunkt einhalten, nimmt die Suche die mit dem kleinsten zeitgewichteten Fehler der Ausgangsspannung:

```
J = Σ t · |Δv_out|
```

Zwei Störungen zählen: ein Sprung des Laststroms um die Hälfte und ein Sprung des Tastgrads um ein Zehntel, wie ihn eine Änderung der Eingangsspannung verursacht. Resonanzspitzen der Schleife oberhalb des Durchtritts werden klein gehalten, damit eine kleine Änderung die Reserve nicht aufbraucht.

## Annahmen und Grenzen

- Nicht lückender Betrieb oder Synchrongleichrichter, Abtastung am Anfang einer Schaltperiode, ohmsche Last, keine Totzeit.
- Kleine Signale: Bei einem großen Lastsprung kann der Tastgrad an seine Grenze kommen, das kennt die Auslegung nicht.
- Prüfe das Ergebnis in der [Simulation mit Regler](digital-control.md).

## Quellen

- D. Maksimović, R. Zane: Small-Signal Discrete-Time Modeling of Digitally Controlled PWM Converters, IEEE Trans. Power Electron. 22(6), 2007
- D. Graham, R. C. Lathrop: The synthesis of optimum transient response, Trans. AIEE 72(2), 1953
- K. J. Åström, T. Hägglund: Advanced PID Control, ISA 2006
