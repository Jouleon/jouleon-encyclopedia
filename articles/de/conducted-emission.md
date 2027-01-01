# Leitungsgebundene Störaussendung (150 kHz bis 30 MHz)

> Die Schaltung wird im eingeschwungenen Zustand mit einer Netznachbildung zwischen Versorgung und Wandler simuliert. Die Spannung an deren Messausgängen wird in Harmonische zerlegt und in dBµV neben den Grenzwertlinien gezeigt. Das Ergebnis hilft beim Entwurf und ist kein Konformitätsnachweis.

## Was berechnet wird

Die Störspannung beider Leitungen über der Frequenz, ihr Gleichtakt- und Gegentaktanteil und der Abstand zu einer Grenzwertlinie.

## Wie gerechnet wird

**Zeitverläufe.** Die Schaltung wird simuliert, mit idealen Schaltern oder mit [realen Flanken](switching-edges.md). Parasitäre Induktivitäten und Kapazitäten, die du eingibst, sind dabei.

**Von den Bauteilen zum Messausgang.** Jeder Halbleiter wird durch eine Quelle mit seinem simulierten Verlauf ersetzt. Der Rest der Schaltung ist linear, deshalb liefert eine Wechselstromrechnung je Harmonischer die Spannung an der Netznachbildung exakt, auch 100 dB unter der Zwischenkreisspannung.

**Pegel** einer Harmonischen mit dem Effektivwert V sowie Gleichtakt (cm) und Gegentakt (dm):

```
Pegel = 20 · log10(V / 1 µV)
V_cm = (V_1 + V_2) / 2        V_dm = (V_1 − V_2) / 2
```

**Empfänger.** Bei fester Schaltfrequenz liegt nur eine Linie in der Bandbreite von 9 kHz, und Spitzen-, Quasispitzen- und Mittelwertdetektor zeigen dasselbe. Bei Sinus-PWM und Netzgleichrichtern fallen viele Linien hinein. Jouleon berechnet dann die drei Detektoren nach CISPR 16-1-1 mit ihren Zeitkonstanten.

## Annahmen und Grenzen

- Enthalten ist nur, was gezeichnet oder eingegeben ist. Kopplung über Felder, die Induktivität der Verdrahtung und die Parasiten der Bauteile entscheiden oft oberhalb einiger 10 MHz.
- Mit idealen Schaltern sind die Pegel bei hohen Frequenzen zu hoch, weil eine reale Flanke Zeit braucht.
- Ein Abstand zur Grenzwertlinie ist keine bestandene Prüfung. Das zeigt nur eine Messung.

## Quellen

- CISPR 16-1-1: specification for radio disturbance and immunity measuring apparatus
- C. A. Desoer, E. S. Kuh: Basic Circuit Theory, McGraw-Hill 1969, ch. 16
