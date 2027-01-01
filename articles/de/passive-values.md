# Induktivität und Kapazität aus Abmessungen

> Der L/C-Rechner nutzt geschlossene Formeln für Kerne, Drähte, Kabel, Leiterbahnen und Platten sowie für Filter aus einer gewünschten Welligkeit. Jede Formel hat einen Bereich, in dem sie gilt.

## Was berechnet wird

Eine Induktivität oder Kapazität aus Abmessungen, Material und Windungszahl oder aus einer gewünschten Welligkeit oder Resonanzfrequenz.

## Wie gerechnet wird

**Kern mit Luftspalt:** magnetischer Widerstand wie im [Spulenrechner](inductor-design.md). Mit dem Katalogwert A_L:

```
L = A_L · N²
```

**Platten- und Vielschichtkondensator** mit k Lagen, Fläche A und Abstand d:

```
C = ε0 · ε_r · A · k / d
```

**Serienwiderstand** aus dem Verlustwinkel:

```
ESR = tan δ / (2π · f · C)
```

**Leiter** je Meter, hier bei hoher Frequenz: eine Doppelleitung mit Radius r und Abstand D sowie ein Koaxialkabel mit den Radien a und b:

```
Doppelleitung:  L' = µ0/π · arcosh(D / (2r))
Koaxialkabel:   L' = µ0/(2π) · ln(b/a)      C' = 2π·ε0·ε_r / ln(b/a)
```

Leiterbahnen über einer Massefläche folgen den Microstrip-Formeln von Hammerstad.

**Schwingkreis** aus Resonanzfrequenz f_r und Kennimpedanz Z_0:

```
L_r = Z_0 / (2π · f_r)        C_r = 1 / (2π · f_r · Z_0)
```

**Filter** aus der Welligkeit, siehe [Ausgangskondensator](output-capacitor.md).

## Annahmen und Grenzen

- Drähte sind viel länger als dick oder voneinander entfernt. Enden und Biegungen sind nicht enthalten.
- Die Plattenformel vernachlässigt das Feld an den Rändern.
- Keramikkondensatoren verlieren mit der Gleichspannung Kapazität. Dafür braucht es die Kurve aus dem Datenblatt, siehe [spannungsabhängige Kondensatoren](nonlinear-lc.md).
- Für jede andere Form gibt es die [2D-Feldlösung](field-method.md).

## Quellen

- F. W. Grover: Inductance Calculations, Van Nostrand 1946
- D. M. Pozar: Microwave Engineering, 4th ed., Wiley 2012, section 3.8
- C. W. T. McLyman: Transformer and Inductor Design Handbook, 3rd ed., Marcel Dekker 2004
