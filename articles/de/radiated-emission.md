# Gestrahlte Störaussendung (30 MHz bis 300 MHz)

> Die Feldstärke an der Antenne wird aus dem Gleichtaktstrom eines Kabels und dem Strom in einer Schleife geschätzt. Was nicht bekannt ist, etwa das ferne Ende des Kabels oder die Massefläche, wird als Band vom niedrigsten bis zum höchsten Fall berechnet.

## Was berechnet wird

Die Feldstärke in dBµV/m in 1, 3 oder 10 m Abstand für einen gegebenen Strom und der Strom, bei dem das Feld eine Grenzwertlinie erreichen würde.

## Wie gerechnet wird

**Kabel.** Das Kabel wird in kurze Stücke geteilt. Jedes strahlt wie ein kleines Stromelement, mit allen drei Anteilen seines Felds, die mit 1/r, 1/r² und 1/r³ fallen. In 1 m Abstand läge die übliche Fernfeldformel um mehrere dB daneben.

**Schleife.** Eine kleine Stromschleife wird ebenso als magnetischer Dipol berechnet. In großer Entfernung wächst ihr Feld mit Fläche, Strom und dem Quadrat der Frequenz:

```
E ∝ A · I · f² / r
```

**Band.** Das ferne Ende des Kabels kann offen, geschlossen oder unbekannt sein, die Massefläche vorhanden oder nicht. Alle Fälle werden berechnet, gezeigt werden der niedrigste und der höchste.

**Strom.** Er kommt aus einer Messung mit der Stromzange oder aus der Schaltung mit realen Flanken, mit dem Versorgungskabel als Leitung über einer Ebene.

## Annahmen und Grenzen

- Der Strom ist der gesamte Gleichtaktstrom des Kabels. Der Strom eines einzelnen Leiters ist ein anderer Wert.
- Gehäuse, Schirme, Kühlkörper und andere Kabel fehlen. Das Ergebnis ist eine Schätzung und keine Obergrenze.
- Ein Ergebnis darf nicht von einem Abstand auf einen anderen umgerechnet werden. Rechne mit dem anderen Abstand neu.
- Kein Ergebnis sagt, dass ein Grenzwert eingehalten ist.

## Quellen

- C. R. Paul: Introduction to Electromagnetic Compatibility, 2nd ed., Wiley 2006
- C. R. Paul: Analysis of Multiconductor Transmission Lines, 2nd ed., Wiley 2008, section 4.2
