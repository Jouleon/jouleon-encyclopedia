# Schaltenergien: wann und wie viel

> Das Vorzeichen des Stroms an einer Flanke entscheidet, ob ein Schalter hart oder spannungslos einschaltet. Harte Flanken zählen mit der Datenblattenergie, skaliert auf Strom und Spannung der Flanke. Streuinduktivität und Art der Freilaufdiode ändern die Einschaltenergie.

## Was berechnet wird

Welche Flanken eines Brückenzweigs Schaltverluste verursachen und wie groß die Energie jeder dieser Flanken ist.

## Wie gerechnet wird

**Hart oder weich.** Der Strom ist positiv, wenn er aus dem Schaltknoten herausfließt. Am Ende der Einschaltzeit des oberen Schalters ist er I_peak, am Ende der Einschaltzeit des unteren Schalters I_valley:

- I_peak > 0: Der obere Schalter schaltet hart aus, der untere spannungslos ein.
- I_peak < 0: Der untere Schalter schaltet hart ein.
- I_valley > 0: Der obere Schalter schaltet hart ein.
- I_valley < 0: Der untere Schalter schaltet hart aus, der obere spannungslos ein.

**Energie.** Die Datenblattenergie wird skaliert wie beim [MOSFET](mosfet-losses.md) und bei [IGBT und Diode](igbt-diode-losses.md) beschrieben.

**Freilaufbauteil.** E_on eines Datenblatts ist mit einer bestimmten Diode gemessen. Mit einer Body-Diode ist der Rückstrom enthalten, mit einer Schottky-Diode oder einem GaN-Transistor nicht. Hat das Bauteil beide Werte, nimmt Jouleon den, der zur Schaltung passt. Sonst zählt der bekannte Wert unverändert, und ein Hinweis sagt, in welche Richtung das Ergebnis abweicht.

**Streuinduktivität.** Eine Induktivität L im Kommutierungskreis übernimmt einen Teil der Spannung, während der Strom steigt. Sperrwandler und Gegentaktwandler rechnen mit

```
E_on(L) = E_on / (1 + L / L_c)        L_c = V / (di/dt)
```

wobei di/dt aus der Datenblattenergie geschätzt wird.

**Ausgangskapazität.** Reichen Totzeit oder Strom nicht, um den Knoten ganz umzuladen, schaltet der Schalter bei der Restspannung V_r ein und verliert C_oss · V_r² für die beiden Kapazitäten des Zweigs. Das zählt nur, wo C_oss angegeben ist.

## Annahmen und Grenzen

- Die Energien gehören zur Messung im Datenblatt, mit deren Gate-Widerstand und Streuinduktivität.
- Der Faktor für die Streuinduktivität ist eine Schätzung. Gegen eine Simulation der Flanken lag er beim passenden Gate-Widerstand innerhalb von 0,12 des Verhältnisses, bei schnelleren Flanken bis 0,3 zu hoch.
- C_oss ist ein fester, energie- oder ladungsäquivalenter Wert.

## Quellen

- R. W. Erickson, D. Maksimović: Fundamentals of Power Electronics, 3rd ed., Springer 2020, chapters on switch realization and soft switching
- A. Wintrich et al.: Application Manual Power Semiconductors, 2nd ed., SEMIKRON 2015, section 3.3
- B. J. Baliga: Fundamentals of Power Semiconductor Devices, 2nd ed., Springer, ch. 6
