# Reale Schaltflanken und Doppelpulstest

> Für den genauen Blick auf eine Flanke ersetzt ein Transistormodell mit Gate, spannungsabhängigen Kapazitäten und Diodenrückstrom den idealen Schalter. Die Simulation zeigt dann Miller-Plateau, Überschwinger und Schwingungen, und daraus ergeben sich die Energien E_on und E_off.

## Was berechnet wird

Die Verläufe einer einzelnen Schaltflanke in Nanosekunden, Schaltenergien, dv/dt, di/dt, Überspannung und Rückstrom. Der Doppelpulstest macht das für eine Halbbrücke mit beliebigem Gate-Widerstand und beliebiger Streuinduktivität.

## Wie gerechnet wird

**Transistor.** In der Sättigung folgt der Kanal einem Potenzgesetz, im linearen Bereich gilt R_DS(on) aus dem Datenblatt:

```
I_D = k · (V_GS − V_th)^α
```

**Kapazitäten** kommen aus den Datenblattkurven C_iss, C_oss und C_rss über der Spannung. Jouleon integriert ihre Ladung, deshalb geht bei keiner Schrittweite Ladung verloren.

**Diodenrückstrom** folgt einem Ladungsmodell mit zwei Zeitkonstanten aus den Datenblattwerten Q_rr und I_RM.

**IGBT.** Der Kanal ist derselbe wie beim MOSFET, dahinter liegt eine Schleusenspannung. Ein Teil des Stroms klingt nach dem Ausschalten mit eigener Zeitkonstante ab (Schweifstrom).

**Energien** sind das Integral aus Spannung mal Strom:

```
E = ∫ v_DS · i_D dt
```

Das Einschalten zählt, bis die Spannung gefallen ist, das Ausschalten, bis der Strom gefallen ist. Was die Schwingung danach verliert, wird getrennt angegeben.

## Annahmen und Grenzen

- Die Sperrschichttemperatur ist während der Flanke konstant. Die Sperrverzögerungsladung hängt nicht von ihr ab.
- Kein Lawinendurchbruch: Eine Spannung über der Nennspannung wird berechnet, nicht begrenzt.
- Das Ergebnis hängt stark von den Streuinduktivitäten ab. Ohne gute Werte zeigt es die Richtung, nicht die genaue Zahl.

## Quellen

- T. Sakurai, A. R. Newton: Alpha-power law MOSFET model, IEEE J. Solid-State Circuits 25(2), 1990
- P. O. Lauritzen, C. L. Ma: A simple diode model with reverse recovery, IEEE Trans. Power Electron. 6(2), 1991
- M. E. Hosea, L. F. Shampine: Analysis and implementation of TR-BDF2, Appl. Numer. Math. 20, 1996
