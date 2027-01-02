# Verluste und Temperaturen in der Android-App

> Die Verluste kommen aus den simulierten Strömen der zweiten Hälfte des Laufs. Mit gezeichnetem Wärmenetz wird die Sperrschichttemperatur gemeinsam mit den Verlusten gelöst, sonst gilt die eingestellte Temperatur. Temperaturkoeffizienten und Bezugspunkt der Schaltenergien sind fest.

## Was berechnet wird

Durchlass-, Schalt- und Sperrverzögerungsverlust jedes MOSFETs, Schalters und jeder Diode nach einem Zeitlauf, der Verlust jedes Widerstands, der ein Wärmenetz heizt, sowie die Temperaturen.

## Wie gerechnet wird

Gemittelt wird über ganze Schaltperioden in der zweiten Hälfte des Laufs, damit das Einschwingen nicht zählt. Schaltet nichts, zählt die Periode der Sinus- oder Pulsquelle; passt sie nicht in die zweite Hälfte, wird über die zweite Hälfte gemittelt. Den Weg beschreibt der Artikel [Verluste aus Zeitverläufen](losses-from-waveforms.md).

Die Android-App nutzt diese festen Werte, weil ihre Bauteile nur wenige Parameter haben:

```
R_DS(on)(T_j) = R_on · (1 + 0,006 · (T_j − 25 °C))
E_on(T_j) = E_on · (1 + 0,003 · (T_j − 25 °C))
E_off(T_j) = E_off · (1 + 0,002 · (T_j − 25 °C))
V_F(T_j) = V_F0 − 0,002 V/K · (T_j − 25 °C)
r_F(T_j) = r_F0 · (1 + 0,004 · (T_j − 25 °C))
E = E_ref · (I / 10 A) · (V / 48 V)
```

Die eingegebenen Energien gehören also zu 10 A und 48 V. E_rec hängt nicht von der Temperatur ab. Die Body-Diode eines MOSFETs hat den Widerstand R_on und keinen Sperrverzögerungsverlust.

**Widerstand.** Das Symbol für die Verluste eines Bauteils nimmt auch einen Widerstand an. Er speist R · i² in seinen Knoten ein, mit konstantem R. Sein Verlust hat eine eigene Zeile und zählt nicht zur Summe der Halbleiterverluste.

**Temperatur.** Ohne thermische Bauteile gelten alle Verluste bei der eingestellten Sperrschichttemperatur. Mit einem Wärmenetz speist jedes Bauteil seinen Verlust in seinen Knoten ein, und Verluste und Temperaturen werden wiederholt, bis sie zusammenpassen, siehe [Sperrschichttemperatur](junction-temperature.md).

**Temperaturen im Plot.** Mit einem Wärmenetz wird die Schaltung danach ein zweites Mal simuliert, jetzt mit dem [Temperaturverlauf](temperature-course.md). Sie startet bei den Temperaturen des eingeschwungenen Zustands, denn ein Kühlkörper braucht Minuten und der Lauf dauert Millisekunden. Spannungen und Ströme im Plot stammen aus diesem zweiten Lauf. „Aufheizung“ im Plot zeigt den Weg von der Umgebungstemperatur zum eingeschwungenen Zustand mit konstanten mittleren Verlusten, über die fünffache Summe der thermischen Zeitkonstanten.

Eine Schaltung nur aus thermischen Bauteilen wird ganz ohne Halbleiter berechnet, im eingeschwungenen Zustand oder als [Erwärmungskurve](temperature-course.md).

## Annahmen und Grenzen

- Die Verluste kommen aus dem ersten Lauf mit den eingegebenen Durchlasswerten. Der zweite Lauf passt Einschaltwiderstand und Flussspannung einmal je Schaltperiode an, in langen Läufen seltener (höchstens 2000-mal), und 200-mal je Lauf, wenn nichts schaltet; die Verluste werden daraus nicht neu berechnet.
- Eine Sperrschicht ohne Wärmekapazität folgt dem Einschaltstrom sofort und kann im Plot viel heißer aussehen als im eingeschwungenen Zustand. Verlässt sie den Bereich des Bauteilmodells, hat der Plot keine Temperaturen für den Lauf und meldet das; Spannungen und Ströme stammen dann aus dem ersten Lauf. Eine Wärmekapazität an der Sperrschicht hilft.
- Die Aufheizkurve rechnet von Anfang an mit den Verlusten des eingeschwungenen Zustands. In Wirklichkeit ändern sie sich mit der Temperatur.
- Ein Bauteil ohne gezeichneten Weg zur Umgebung oder zu einer festen Temperatur bekommt 40 K/W zur Umgebung. Zeichne den Weg, damit die Temperatur aussagekräftig ist.
- Ohne Umgebungssymbol gilt die eingestellte Sperrschichttemperatur als Umgebungstemperatur des Wärmenetzes.
- Bei thermischem Weglaufen zeigt die App eine Warnung und die Verluste bei Umgebungstemperatur. Lässt sich das Wärmenetz aus einem anderen Grund nicht lösen, erscheinen die Verluste bei der eingestellten Sperrschichttemperatur.
- Ist die Schaltung in der zweiten Hälfte des Laufs nicht eingeschwungen, stimmen die Verluste nicht. Wähle eine längere Simulationszeit.
- Ein Name ohne passenden Halbleiter oder Widerstand in der Schaltung ist ein Fehler am Symbol für die Verluste.
- Eigene Temperaturkoeffizienten und Datenblatttabellen gibt es in der Desktop-Anwendung.

## Quellen

- D. Graovac, M. Pürschel: IGBT Power Losses Calculation Using the Data-Sheet Parameters, Infineon application note v1.1, 2009
- Source code of the calculation: <https://github.com/jouleon/jouleon-android>
