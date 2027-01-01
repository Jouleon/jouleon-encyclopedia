# Transformatorrechner

> Die Durchflutungen aller Wicklungen heben sich auf. Aus der Reihenfolge der Lagen folgt das Magnetfeld im Wickelfenster, daraus der Kupferverlust jeder Lage und die Streuinduktivität. Die angelegte Spannung ergibt Fluss und Kernverlust.

## Was berechnet wird

Kupferverlust jeder Wicklung, Kernverlust, Hauptinduktivität, Streuinduktivität und Temperatur eines Transformators mit beliebiger Reihenfolge der Lagen.

## Wie gerechnet wird

**Feld im Fenster.** Jede Lage trägt ihre Durchflutung bei. Verschachtelte Wicklungen halten das Feld klein und damit Verluste und Streuung.

**Kupferverlust** einer Lage für jede Harmonische, mit F_a und F_b als Durchflutung auf beiden Seiten und N als Windungszahl der Lage:

```
P = R_dc / N² · ((F_b − F_a)² · φ1 + 2 · F_a · F_b · φ2)
```

φ1 und φ2 sind die Funktionen von Dowell für das Verhältnis von Lagendicke zu Eindringtiefe. φ1 steht für den Skineffekt, φ2 für den Proximity-Effekt.

**Streuinduktivität** aus der Energie des Felds im Fenster:

```
½ · L_σ · I² = ½ · µ0 · ∫ H² dV
```

**Fluss** aus der Spannung, für eine Brücke mit dem Tastgrad D:

```
ΔB = V · D / (2 · f · N · A_e)
```

Kernverlust und Temperatur folgen wie im [Spulenrechner](inductor-design.md).

## Annahmen und Grenzen

- Die Ströme aller Wicklungen haben dieselbe Form. Ein Sperrwandler, dessen Wicklungen nacheinander leiten, passt nicht dazu.
- Der Magnetisierungsstrom ist im Kupferverlust vernachlässigt.
- Die Streuinduktivität gilt für niedrige Frequenzen und ein Fenster, das viel höher ist als die Wicklung dick.
- HF-Litze ist nicht modelliert. Gib stattdessen eine Tabelle des Wechselstromwiderstands ein.

## Quellen

- P. L. Dowell: Effects of eddy currents in transformer windings, Proc. IEE 113(8), 1966
- J.-P. Vandelac, P. D. Ziogas: A novel approach for minimizing high-frequency transformer copper losses, IEEE Trans. Power Electron. 3(3), 1988
- C. W. T. McLyman: Transformer and Inductor Design Handbook, 3rd ed., Marcel Dekker 2004
