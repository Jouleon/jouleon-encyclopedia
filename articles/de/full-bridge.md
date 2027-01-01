# Vollbrücke mit Phasenverschiebung, analytisch

> Der Primärstrom wird Stück für Stück für Kommutierung, Energieübertragung und Freilauf berechnet, einschließlich des Tastgrads, den die Streuinduktivität kostet. Eine Energiebilanz entscheidet, ob die beiden Zweige spannungslos einschalten.

## Was berechnet wird

Tastgrad, Tastgradverlust, Ströme, spannungsloses Schalten, Verluste und Sperrschichttemperaturen einer isolierten Vollbrücke mit Phasenverschiebung und Ausgangsspule.

## Wie gerechnet wird

Jede Halbperiode T_h = 1/(2 · f_sw) hat drei Teile:

- **Kommutierung:** Die Eingangsspannung kehrt den Primärstrom durch die Streuinduktivität L_lk um. Die Sekundärseite ist so lange kurzgeschlossen, und es wird keine Leistung übertragen.
- **Energieübertragung:** Der Spulenstrom steigt vom Tal zum Scheitel.
- **Freilauf:** Die Primärseite ist kurzgeschlossen, und der Spulenstrom fällt.

Jouleon löst die drei Teile exakt. Ohne Welligkeit ergibt das den bekannten Tastgradverlust:

```
ΔD = 4 · L_lk · f_sw · I_out / (n · V_in)        D_eff = D − ΔD
```

**Spannungsloses Schalten.** Die Energie in der Induktivität muss beide Ausgangskapazitäten eines Zweigs umladen:

```
½ · L · I² ≥ C_oss · V_in²
```

Dem voreilenden Zweig hilft die zurückgespiegelte Ausgangsspule, er schafft das fast immer. Der nacheilende Zweig hat nur L_lk. Reicht die Energie nicht, schaltet der Schalter bei der Restspannung V_r ein und verliert C_oss · V_r².

Jedes Ausschalten ist hart, beim voreilenden Zweig bei I_peak/n, beim nacheilenden beim Freilaufstrom. Gleichrichterdioden bringen ihre Sperrverzögerungsenergie dazu. Siehe [Schaltenergien](switching-energy.md) und [Sperrschichttemperatur](junction-temperature.md).

## Annahmen und Grenzen

- Kein Magnetisierungsstrom. In Wirklichkeit hilft er dem nacheilenden Zweig beim spannungslosen Schalten.
- Keine Totzeit, kein Schwingen des Gleichrichters, kein Verlust des Übertragers.
- Die Ausgangsspule arbeitet nicht lückend.

## Quellen

- J. A. Sabaté et al.: Design considerations for high-voltage high-power full-bridge zero-voltage-switched PWM converter, IEEE APEC 1990, pp. 275–284
- R. W. Erickson, D. Maksimović: Fundamentals of Power Electronics, 3rd ed., Springer 2020, ch. 6
