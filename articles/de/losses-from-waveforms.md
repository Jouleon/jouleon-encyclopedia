# Verluste aus simulierten Zeitverläufen

> Die Schaltung wird mit idealen Schaltern simuliert. Danach werden die Datenblattmodelle auf die simulierten Ströme angewendet: Durchlass als Integral über die Zeit, Schalten als eine Energie je Schaltereignis im Mittelungsfenster.

## Was berechnet wird

Durchlass-, Schalt- und Sperrverzögerungsverlust jedes Halbleiters einer simulierten Schaltung und der Verlust jedes Widerstands, der ein Wärmenetz heizt, als Mittelwert über ein Fenster aus ganzen Perioden.

## Wie gerechnet wird

**Durchlass** über die Zeit, in der das Bauteil Strom führt, mit dem Fenster von t_a bis t_b und T = t_b − t_a:

```
P_cond = (V_0(T_j) · ∫ i dt + r(T_j) · ∫ i² dt) / T
```

Beim MOSFET ist V_0 null und r gleich R_DS(on). Der Strom verläuft zwischen zwei berechneten Punkten linear, deshalb sind die Integrale exakt.

**Schalten.** Die Simulation führt jedes Schaltereignis mit Strom und Spannung auf. Jedes trägt eine Energie bei:

```
P_sw = (Σ E_on + Σ E_off + Σ E_rec) / T
```

Die Energien werden aus dem Datenblatt skaliert, siehe [Schaltenergien](switching-energy.md). Ein Einschalten, während die antiparallele Diode leitet, geschieht spannungslos und kostet nichts. Ist C_oss angegeben, zeigt die Ladung, die die Diode in der Totzeit geführt hat, ob der Knoten ganz umgeladen worden wäre.

**Widerstand.** Seine gesamte elektrische Leistung wird zu Wärme:

```
P = R(T) · ∫ i² dt / T_Fenster
R(T) = R_ref · (1 + α · (T − T_ref))
```

Der Temperaturkoeffizient α ist null, solange du ihn in der Desktop-Anwendung nicht eingibst, und der Widerstand ist dann konstant.

Mit einem Wärmenetz folgen die Durchlasswerte der Sperrschichttemperatur. Die Desktop-Anwendung simuliert die Schaltung neu, bis beides zusammenpasst, die Android-App wertet die Verluste mit denselben Verläufen neu aus, siehe [Sperrschichttemperatur](junction-temperature.md).

## Annahmen und Grenzen

- Ideale Schalter: Eine Flanke hat keine Dauer, dv/dt, Überschwinger und Schwingungen kommen nicht vor.
- Die Schaltenergie wird nachträglich addiert und wirkt nicht auf die Verläufe zurück.
- Eine Sprung- oder Pulsquelle springt zwischen zwei berechneten Punkten. Der Verlust eines Widerstands direkt an einer solchen Quelle ist deshalb um bis zu einen Zeitschritt je Sprung ungenau.
- R(T) ist eine Gerade. Mit einer Stromquelle und einem großen positiven α kann die Temperatur weglaufen, und Jouleon meldet das.
- Das Fenster muss ganze Perioden einer eingeschwungenen Schaltung enthalten, sonst stimmt der Mittelwert nicht.

## Quellen

- D. Graovac, M. Pürschel: IGBT Power Losses Calculation Using the Data-Sheet Parameters, Infineon application note v1.1, 2009, section 2
- A. Wintrich et al.: Application Manual Power Semiconductors, 2nd ed., SEMIKRON 2015, section 3.3
- IEC 60115-1: Fixed resistors for use in electronic equipment, temperature coefficient of resistance
