# Dual Active Bridge, analytisch

> Zwei Vollbrücken arbeiten mit 50 % Tastgrad an einer Serieninduktivität. Die Phasenverschiebung zwischen ihnen stellt die Leistung ein. Der Spulenstrom ist stückweise linear, und sein Wert an jeder Flanke entscheidet, ob die Brücke hart oder spannungslos schaltet.

## Was berechnet wird

Leistung, Ströme, spannungsloses Schalten, Verluste und Sperrschichttemperaturen einer Dual Active Bridge mit einfacher Phasenverschiebung, für beide Leistungsrichtungen.

## Wie gerechnet wird

Mit der Phasenverschiebung φ im Bogenmaß, dem Übersetzungsverhältnis n und der Serieninduktivität L auf der Primärseite:

```
P = n · V_1 · V_2 · φ · (π − |φ|) / (2 · π² · f_sw · L)
I_0 = (n · V_2 · (1 − 2·|φ|/π) − V_1) / (4 · f_sw · L)
I_φ = (V_1 · (2·|φ|/π − 1) + n · V_2) / (4 · f_sw · L)
```

I_0 und I_φ sind die Spulenströme an den Flanken der Primär- und der Sekundärbrücke. Dazwischen verläuft der Strom gerade, das ergibt den Effektivwert exakt. Jeder Schalter führt seinen Wicklungsstrom eine halbe Periode lang, sein Effektivstrom ist also der der Wicklung geteilt durch √2.

**Schalten.** Die Primärbrücke schaltet bei −I_0, die Sekundärbrücke bei n · I_φ. Ein positiver Wert heißt spannungsloses Einschalten und hartes Ausschalten bei diesem Strom. Ein negativer Wert heißt hartes Einschalten. Mit d = n · V_2/V_1 liegen die Grenzen (erst Primär-, dann Sekundärbrücke) bei:

```
primary:    |φ| ≥ π/2 · (1 − 1/d)
secondary:  |φ| ≥ π/2 · (1 − d)
```

Die Verluste werden gemeinsam mit der [Sperrschichttemperatur](junction-temperature.md) gelöst.

## Annahmen und Grenzen

- Keine Totzeit, kein Magnetisierungsstrom, kein Verlust im Übertrager.
- Spannungslos heißt hier, dass der Strom das richtige Vorzeichen hat. Ob seine Energie zum Umladen der Ausgangskapazitäten reicht, wird nicht geprüft.

## Quellen

- M. N. Kheraluwala et al.: Performance characterization of a high-power dual active bridge DC-to-DC converter, IEEE Trans. Ind. Appl. 28(6), 1992
- F. Krismer: Modeling and Optimization of Bidirectional Dual Active Bridge DC–DC Converter Topologies, Diss. ETH Zürich 19177, 2010, ch. 2
