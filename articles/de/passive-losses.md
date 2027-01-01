# Verluste passiver Bauteile in der eigenen Schaltung

> Eine gezeichnete Spule oder ein Kondensator ist ideal. Mit zusätzlichen Daten für Kern, Wicklung oder Serienwiderstand wird der Verlust nachträglich aus dem simulierten Strom berechnet, zusammen mit der Temperatur des Bauteils.

## Was berechnet wird

Verluste und Temperaturen von Spulen, Gleichtaktdrosseln und Kondensatoren einer eigenen Schaltung, zum Beispiel eines EMV-Filters.

## Wie gerechnet wird

- **Spule:** Kern- und Wicklungsverlust aus dem simulierten Strom, siehe [Spulenverluste](inductor-losses.md).
- **Gleichtaktdrossel:** Kupferverlust beider Wicklungen und Kernverlust aus dem Gleichtaktstrom mit dem Imaginärteil der Permeabilität.
- **Kondensator:** Verlust im Serienwiderstand aus dem Effektivstrom.

```
P_C = I_rms² · ESR
```

Mit einem Wärmewiderstand wird die Temperatur zusammen mit dem Verlust gelöst.

Ist ein Teil des Verlusts schon in der simulierten Schaltung enthalten, zum Beispiel im gezeichneten Wicklungswiderstand einer Drossel, zählt er in der [Leistungsbilanz](efficiency.md) nur einmal.

## Annahmen und Grenzen

- Die Verluste wirken nicht auf die Verläufe zurück.
- Der ESR ist ein fester Wert. Bei Elektrolytkondensatoren hängt er von Temperatur und Frequenz ab.
- Die Permeabilitätsdaten einer Drossel gelten für kleine Flussdichten.

## Quellen

- K. Venkatachalam et al.: Accurate prediction of ferrite core loss with nonsinusoidal waveforms using only Steinmetz parameters, IEEE COMPEL 2002
- E. C. Snelling: Soft Ferrites, 2nd ed., Butterworths 1988
