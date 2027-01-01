# Verluste im MOSFET

> Der Durchlassverlust ist das Quadrat des Effektivstroms mal dem Einschaltwiderstand bei Sperrschichttemperatur. Der Schaltverlust skaliert die Datenblattenergien E_on und E_off mit Strom, Spannung und Schaltfrequenz.

## Was berechnet wird

Der mittlere Durchlass- und Schaltverlust eines MOSFETs (Silizium, SiC oder GaN) in Watt.

## Wie gerechnet wird

```
R_DS(on)(T_j) = R_25 · (1 + TC · (T_j − 25 °C))
P_cond = I_rms² · R_DS(on)(T_j)
```

Der Koeffizient TC ist die Steigung des Widerstands über der Temperatur, zum Beispiel 0,006 1/K für +0,6 % je Kelvin.

```
E_on(T_j) = E_on,ref · (1 + TC_on · (T_j − 25 °C))
P_sw = f_sw · (E_on · I_on + E_off · I_off) / I_ref · V / V_ref
```

E_off hat ebenso einen eigenen Temperaturkoeffizienten. I_ref und V_ref sind der Prüfpunkt des Datenblatts, I_on und I_off die Ströme an den beiden Flanken, V die Spannung, gegen die der Schalter kommutiert. Ob eine Flanke überhaupt zählt, entscheidet die Regel für hartes und weiches Schalten, siehe [Schaltenergien](switching-energy.md).

Der Effektivstrom kommt aus den Formeln des Wandlers oder aus dem simulierten Verlauf, siehe [Verluste aus Zeitverläufen](losses-from-waveforms.md).

## Annahmen und Grenzen

- Der Widerstand steigt linear mit der Temperatur. Weit außerhalb des Datenblattbereichs ist das eine Extrapolation.
- Die Energien sind linear in Strom und Spannung. E_off bei kleinen Strömen und die Ladung der Ausgangskapazität folgen dem nur grob.
- Die Energien gehören zum Gate-Widerstand und zur Gate-Spannung der Datenblattmessung. Ein anderer Gate-Widerstand ändert sie, siehe [reale Schaltflanken](switching-edges.md).
- Der Verlust der Gate-Ansteuerung ist nicht enthalten.

## Quellen

- R. W. Erickson, D. Maksimović: Fundamentals of Power Electronics, 3rd ed., Springer 2020
- D. Graovac, M. Pürschel: IGBT Power Losses Calculation Using the Data-Sheet Parameters, Infineon application note v1.1, 2009 (linear scaling of the energies)
