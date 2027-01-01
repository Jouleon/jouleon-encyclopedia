# Wechselstromanalyse (Bode-Diagramm)

> Eine Quelle bekommt einen Sinus mit der Amplitude 1, alle anderen werden null. Für jede Frequenz wird die lineare Schaltung mit komplexen Zahlen gelöst. Betrag und Phase eines Knotens sind dann die Übertragungsfunktion von der Quelle zu diesem Knoten.

## Was berechnet wird

Betrag in dB und Phase in Grad der Knotenspannungen über der Frequenz.

## Wie gerechnet wird

Spulen und Kondensatoren werden zu komplexen Impedanzen:

```
Z_L = j·2π·f·L        Z_C = 1 / (j·2π·f·C)
```

Dieselben Knotengleichungen wie beim [Gleichstrom-Arbeitspunkt](dc-operating-point.md) werden bei jeder Frequenz gelöst, jetzt mit komplexen Unbekannten. Betrag und Phase einer Spannung V folgen aus

```
Betrag = 20 · log10(|V| / 1 V)        Phase = arg(V)
```

Die Markierung bei −3 dB zeigt die erste Frequenz, bei der der Betrag den Wert 3 dB unter dem größten im berechneten Bereich kreuzt.

## Annahmen und Grenzen

- Nur lineare Schaltungen. Schalter, Dioden und Transistoren haben ohne Arbeitspunkt keinen Wert und werden abgelehnt. Für einen geschalteten Wandler siehe [Frequenzgang eines Wandlers](frequency-response.md).
- Die Bauteile sind ideal: Eine Spule hat keine Wicklungskapazität, ein Kondensator keine Serieninduktivität, außer sie sind gezeichnet.
- Ein idealer Operationsverstärker hat unbegrenzte Bandbreite. Zeichne den Pol selbst, wenn er wichtig ist.

## Quellen

- J. Vlach, K. Singhal: Computer Methods for Circuit Analysis and Design, 2nd ed., Van Nostrand Reinhold 1994, ch. 4
