# Resonanzwandler CLLC und CLL, analytisch

> Der eingeschwungene Zustand des Schwingkreises wird exakt gelöst, mit den Rechteckspannungen beider Brücken und dem Einschaltwiderstand der Schalter. Die übliche Grundschwingungsnäherung wird für die Verluste nicht verwendet.

## Was berechnet wird

Schwingkreisströme, übertragene Leistung, geschaltete Ströme, spannungsloses Schalten, Verluste und Sperrschichttemperaturen eines CLLC- oder bidirektionalen CLL-Wandlers zwischen zwei Gleichspannungen.

## Wie gerechnet wird

Zwischen zwei Schaltzeitpunkten ist die Schaltung aus Resonanzkondensatoren, Serieninduktivitäten und Hauptinduktivität linear. Ihr Zustand x folgt aus einer Matrixexponentialfunktion plus dem Anteil der konstanten Quellen, Zeitschritte sind nicht nötig:

```
x(t + Δt) = exp(A · Δt) · x(t) + (part from the constant sources)
```

Die beiden Halbperioden sind gespiegelt. Das Newton-Verfahren sucht den Anfangszustand, der diese Bedingung erfüllt:

```
x(T/2) = −x(0)
```

Die Zeitpunkte, an denen der Gleichrichter zu leiten beginnt und aufhört, werden auf dieser Lösung gesucht.

Aus den Strömen folgen Effektivwert und Durchlassverlust jedes Schalters und der Strom im Schaltmoment. Eilt er der Spannung nach, schaltet die treibende Brücke spannungslos ein. Sind Ausgangskapazität und Totzeit angegeben, prüft Jouleon, ob die Ladung zum Umladen des Knotens reicht; sonst geht C_oss · V_r² verloren. Die empfangende Brücke schaltet stromlos.

Die Verluste werden gemeinsam mit der [Sperrschichttemperatur](junction-temperature.md) gelöst, weil der Einschaltwiderstand auf den Schwingkreis wirkt.

## Annahmen und Grenzen

- Synchrongleichrichtung mit idealen Zeitpunkten. Die Totzeit wirkt nicht auf den Schwingkreis.
- Kein Wicklungs- und kein Kernwiderstand.
- Die vier Schalter einer Brücke wirken mit ihrem mittleren Einschaltwiderstand auf den Schwingkreis.

## Quellen

- T. J. Aprille, T. N. Trick: Steady-state analysis of nonlinear circuits with periodic inputs, Proc. IEEE 60(1), 1972
- A. Hillers, D. Christen, J. Biela: Design of a highly efficient bidirectional isolated LLC resonant converter, EPE-PEMC 2012
- C. Moler, C. Van Loan: Nineteen dubious ways to compute the exponential of a matrix, twenty-five years later, SIAM Review 45, 2003
