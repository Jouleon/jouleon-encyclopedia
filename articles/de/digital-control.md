# Regler in der Simulation

> Der Regler arbeitet wie ein Mikrocontroller: Er tastet zu festen Zeitpunkten ab und rechnet, und der neue Tastgrad wirkt erst am Anfang einer Schaltperiode. Die Schaltung zwischen den Abtastungen wird wie sonst simuliert.

## Was berechnet wird

Die Zeitverläufe eines Wandlers im geschlossenen Regelkreis, zum Beispiel nach einem Lastsprung, dazu der Tastgrad über der Zeit.

## Wie gerechnet wird

An jedem Abtastzeitpunkt bekommt der Regler die Spannungen und Ströme unmittelbar davor. Sein Ergebnis liegt nach der Rechenzeit vor und wird am Anfang der nächsten Schaltperiode übernommen, wie in einer echten PWM-Einheit.

Ein PI-Regler rechnet bei jeder Abtastung k mit der Abtastzeit t_s:

```
e[k] = v_ref − v[k]
integral[k] = integral[k−1] + Ki · t_s · e[k]
d[k] = integral[k] + Kp · e[k]
```

Der Tastgrad wird auf seinen Bereich begrenzt. Solange er an einer Grenze steht und der Fehler weiter in diese Richtung drückt, wird der Integralanteil festgehalten, damit er nicht davonläuft.

In der Desktop-Anwendung kann der Regler auch ein Skript sein. Es kann Frequenz, Phasenverschiebung und Schaltzustände stellen und sofort auf Komparatoren reagieren, zum Beispiel für eine Stromregelung mit Spitzenwert.

Die Android-App hat den PI-Regler ohne Rechenzeit: Eine Abtastung am Anfang einer Schaltperiode stellt schon den Tastgrad dieser Periode. Die Verstärkungen für eine gewünschte Stabilität kann die Desktop-Anwendung [berechnen](controller-design.md).

## Annahmen und Grenzen

- Der Regler rechnet mit voller Genauigkeit. Die Auflösung von Wandler und PWM-Zähler kommt nicht vor.
- Sensoren sind ideal, außer sie sind modelliert, siehe [Messkette](measurement-chain.md).
- Ein geschlossener Regelkreis ist immer ein [Zeitverlauf](transient.md). Die direkte Suche nach dem [eingeschwungenen Zustand](steady-state.md) kennt den inneren Zustand eines Reglers nicht.

## Quellen

- S. Buso, P. Mattavelli: Digital Control in Power Electronics, 2nd ed., Morgan & Claypool 2015, ch. 2 and 3
