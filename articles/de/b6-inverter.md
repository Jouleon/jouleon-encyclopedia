# Drehstrom-Wechselrichter (B6), analytisch

> Mit Sinus-PWM und sinusförmigem Phasenstrom hängen Mittelwert und Effektivwert der Ströme von IGBT und Diode nur von Stromamplitude, Modulationsgrad und Leistungsfaktor ab. Die Schaltverluste werden über die Halbwelle gemittelt.

## Was berechnet wird

Durchlass- und Schaltverluste der sechs IGBTs und sechs Dioden eines dreiphasigen Zweipunkt-Wechselrichters und ihre Sperrschichttemperaturen.

## Wie gerechnet wird

Mit der Amplitude Î des Phasenstroms, dem Modulationsgrad m und dem Leistungsfaktor cos φ:

```
IGBT:   I_avg = Î · (1/(2π) + m·cosφ/8)
        I_rms² = Î² · (1/8 + m·cosφ/(3π))
Diode:  I_avg = Î · (1/(2π) − m·cosφ/8)
        I_rms² = Î² · (1/8 − m·cosφ/(3π))
```

Der Durchlassverlust folgt aus beiden Werten, siehe [Verluste in IGBT und Diode](igbt-diode-losses.md). Bei negativem Leistungsfaktor (Generatorbetrieb) wandert die Belastung vom IGBT zur Diode.

**Schalten.** Ein Bauteil schaltet nur in seiner eigenen Halbwelle, beim jeweiligen Augenblickswert. Der Mittelwert über den Sinus ist

```
P_sw = f_sw · E(Î, V_dc, T_j) · k(K_i)
k(K_i) = Γ((K_i + 1)/2) / (2·√π · Γ(K_i/2 + 1))
```

Für K_i = 1 ist das der bekannte Faktor k = 1/π.

## Annahmen und Grenzen

- Die Schaltfrequenz ist viel höher als die Ausgangsfrequenz, und der Phasenstrom hat keine Welligkeit.
- Sinusmodulation ohne dritte Harmonische, 0 ≤ m ≤ 1. Totzeit und minimale Pulsbreiten sind vernachlässigt.
- Alle drei Zweige sind gleich. Die Sperrschichttemperatur ist der Mittelwert; ihre Welligkeit mit der Ausgangsfrequenz ist nicht enthalten. Siehe dazu [Temperaturverlauf](temperature-course.md).

## Quellen

- D. Graovac, M. Pürschel: IGBT Power Losses Calculation Using the Data-Sheet Parameters, Infineon application note v1.1, 2009, section 4
- A. Wintrich et al.: Application Manual Power Semiconductors, 2nd ed., SEMIKRON 2015, section 3.3
