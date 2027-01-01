# Hochsetzsteller, analytisch

> Tastgrad und Ströme folgen aus dem idealen Hochsetzsteller, im nicht lückenden oder, mit einer Diode als Gleichrichter, im lückenden Betrieb. Der untere Schalter schaltet hart gegen die Ausgangsspannung. Eine Diode bringt ihren Sperrverzögerungsverlust dazu.

## Was berechnet wird

Betriebsart, Tastgrad, Ströme, Verluste und Sperrschichttemperaturen eines Hochsetzstellers mit Diode oder synchronem MOSFET als Gleichrichter.

## Wie gerechnet wird

**Nicht lückender Betrieb** (der Spulenstrom wird nie null):

```
D = 1 − V_in / V_out        I_L = I_out · V_out / V_in
I_L,rms² = I_L² + ΔI²/12
I_Q,rms = I_L,rms · √D      I_R,rms = I_L,rms · √(1 − D)
I_R,avg = I_out
```

Q ist der Schalter, R der Gleichrichter. Q schaltet im Tal I_L − ΔI/2 ein und am Scheitel I_L + ΔI/2 aus, beides gegen V_out.

**Lückender Betrieb** (nur mit Diode, wenn I_L < ΔI/2; D_c ist der Tastgrad von oben):

```
D = D_c · √(2 · I_L / ΔI)        I_pk = √(2 · I_L · ΔI)
D_2 = D · V_in / (V_out − V_in)
I_Q,rms² = I_pk² · D / 3         I_R,rms² = I_pk² · D_2 / 3
```

Der Schalter schaltet dann stromlos ein, und nur sein Ausschalten bei I_pk zählt.

Eine Diode bringt im nicht lückenden Betrieb den Sperrverzögerungsverlust f_sw · E_rec beim Talstrom dazu. Mit einem synchronen MOSFET darf das Tal negativ werden; dann schaltet der Gleichrichter hart aus und der Schalter spannungslos ein. Siehe [Schaltenergien](switching-energy.md) und [Sperrschichttemperatur](junction-temperature.md).

## Annahmen und Grenzen

- Ideale Schalter für die Ströme, feste Ein- und Ausgangsspannung.
- Die Ladung der Ausgangskapazitäten und das Leiten in der Totzeit sind nicht enthalten.

## Quellen

- R. W. Erickson, D. Maksimović: Fundamentals of Power Electronics, 3rd ed., Springer 2020, ch. 2 and 5
