# Frequenzgang eines geschalteten Wandlers

> Der Wandler wird zuerst in den eingeschwungenen Zustand gebracht. Dann bekommt eine Quelle, ein Tastgrad, eine Phasenverschiebung oder die Frequenz einen winzigen Sinus, und die Reaktion wird exakt berechnet, einschließlich der Verschiebung jedes Schaltzeitpunkts. Nichts wird gemittelt.

## Was berechnet wird

Verstärkung und Phase von einer kleinen Störung zu einer beliebigen Spannung oder einem Strom, Ein- und Ausgangsimpedanz sowie die Schleifenverstärkung mit Phasen- und Amplitudenreserve.

## Wie gerechnet wird

Zwischen zwei Schaltzeitpunkten ist die Schaltung linear, die Abweichung vom eingeschwungenen Zustand folgt also exakt aus einer Matrixexponentialfunktion. An einem Schaltzeitpunkt, der sich um δt verschiebt, springt die Abweichung w (davor und danach):

```
w_after = w_before + (f_before − f_after) · δt
```

f ist die Änderungsrate des Zustands vor und nach dem Zeitpunkt. Ein Tastgrad verschiebt die Flanke direkt, ein Diodenstrom verschiebt den Augenblick, in dem die Diode aufhört zu leiten.

Nach einer Periode muss sich die Abweichung wiederholen. Diese Bedingung liefert die Abweichung, und ihr Anteil bei der gewählten Frequenz ist das Ergebnis. Der Einfluss der Abtastung durch die Schaltzeitpunkte ist damit enthalten, auch nahe der halben Schaltfrequenz.

**Schleifenverstärkung.** Mit dem Regler wird die Verstärkung um die ganze Schleife berechnet. Die Phasenreserve wird dort abgelesen, wo der Betrag durch 1 geht, die Amplitudenreserve dort, wo die Phase durch −180° geht.

## Annahmen und Grenzen

- Kleine Signale. Nahe der Grenze zwischen lückendem und nicht lückendem Betrieb ist der lineare Bereich klein.
- Das Ergebnis zeigt nur den Anteil bei der Störfrequenz, nicht die Mischprodukte mit der Schaltfrequenz.
- Erreichen zwei Bauteile aus verschiedenen Gründen im selben Augenblick ihre Grenze, endet die Rechnung mit einem Fehler.

## Quellen

- D. Maksimović, R. Zane: Small-Signal Discrete-Time Modeling of Digitally Controlled PWM Converters, IEEE Trans. Power Electron. 22(6), 2007
- R. I. Leine, H. Nijmeijer: Dynamics and Bifurcations of Non-Smooth Mechanical Systems, Springer 2004, ch. 7
