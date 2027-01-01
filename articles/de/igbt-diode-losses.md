# Verluste in IGBT und Diode

> Der Durchlass ist eine Schleusenspannung plus ein differenzieller Widerstand, deshalb braucht der Durchlassverlust Mittelwert und Effektivwert des Stroms. Die Energien E_on, E_off und E_rec werden mit Potenzgesetzen in Strom und Spannung aus dem Datenblatt skaliert.

## Was berechnet wird

Der mittlere Durchlass- und Schaltverlust eines IGBTs sowie der Durchlass- und Sperrverzögerungsverlust einer Diode.

## Wie gerechnet wird

```
v(i) = V_0(T_j) + r(T_j) · i
P_cond = V_0(T_j) · I_avg + r(T_j) · I_rms²
V_0(T_j) = V_0,ref + TC_V · (T_j − T_ref)
r(T_j) = r_ref · (1 + TC_r · (T_j − T_ref))
```

V_0 ist die Schleusenspannung (V_CE0 oder V_F0) und r der differenzielle Widerstand (r_CE oder r_F) der Ausgangskennlinie.

```
E = E_ref · (I/I_ref)^K_i · (V/V_ref)^K_v · (1 + TC_E · (T_j − T_ref,E))
P_sw = f_sw · E
```

E steht für E_on und E_off des IGBTs oder für E_rec der Diode. Typische Exponenten sind K_i ≈ 1 und K_v ≈ 1,3 bis 1,4 beim IGBT und rund 0,6 für beide bei der Diode. Jedes Bauteil der Bibliothek hat eigene Werte.

## Annahmen und Grenzen

- Die Ausgangskennlinie ist eine Gerade. Bei Strömen weit unter dem angepassten Bereich ist der Verlust zu hoch oder zu niedrig.
- Die Temperaturkoeffizienten gelten zwischen den Datenblatttemperaturen, meist 25 °C und 125 bis 175 °C. Außerhalb ist das Ergebnis eine Extrapolation.
- Die Skalierung gilt für hartes Schalten mit induktiver Last und dem Gate-Widerstand des Datenblatts.
- Der Einschaltverlust der Diode ist vernachlässigt.

## Quellen

- D. Graovac, M. Pürschel: IGBT Power Losses Calculation Using the Data-Sheet Parameters, Infineon application note v1.1, 2009
- A. Wintrich, U. Nicolai, W. Tursky, T. Reimann: Application Manual Power Semiconductors, 2nd ed., SEMIKRON 2015, section 3.3
