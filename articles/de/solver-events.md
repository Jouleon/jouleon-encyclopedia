# Schalter und Dioden: Schaltzeitpunkte finden

> Zwischen zwei Schaltzeitpunkten ist die Schaltung linear. Jouleon findet jeden Zeitpunkt, an dem ein Gate oder eine Diode wechselt, beendet den Schritt genau dort, bestimmt den neuen Zustand aller Dioden und rechnet mit der neuen Schaltung weiter.

## Was berechnet wird

Die Zeitpunkte, an denen Schalter, Dioden, IGBTs und Thyristoren ihren Zustand wechseln, und die Ströme und Spannungen direkt davor und danach.

## Wie gerechnet wird

**Gate-Flanken** sind im Voraus bekannt. Ein Zeitschritt endet immer genau auf ihnen.

**Dioden** wechseln von selbst. Eine leitende Diode schaltet aus, wo ihr Strom durch null geht. Eine sperrende schaltet ein, wo ihre Spannung die Schleusenspannung V_F0 erreicht. Überschreitet ein Schritt einen solchen Punkt, wird der Zeitpunkt mit einer Geraden zwischen beiden Enden des Schritts gesucht, hier für den Strom i:

```
t_0 = t + h · i(t) / (i(t) − i(t+h))
```

Der Schritt wird dann bis t_0 wiederholt, wenn nötig mehrmals, weil der wirkliche Verlauf nicht gerade ist.

**Der neue Zustand.** Im Zeitpunkt selbst können Kondensatorspannungen und Spulenströme nicht springen. Jouleon hält sie fest und löst die Schaltung noch einmal:

- An einer Gate-Flanke beginnen alle Dioden als sperrend.
- Führt eine Diode negativen Strom, wird die mit dem negativsten ausgeschaltet. Sonst wird die eingeschaltet, deren Spannung am weitesten über der Schleusenspannung liegt.
- Das wiederholt sich mit je einer Diode, bis jede Diode ihre Bedingung erfüllt.

So übernimmt eine Freilaufdiode den Strom einer Spule in dem Augenblick, in dem der Schalter öffnet. Beide Werte, davor und danach, werden gespeichert, und das Diagramm zeigt eine senkrechte Flanke. Die [Schaltverluste](losses-from-waveforms.md) nutzen genau diese Werte.

**IGBTs** verhalten sich wie eine Diode, die nur bei eingeschaltetem Gate leiten darf. **Thyristoren** brauchen das Gate nur zum Einschalten und leiten, bis ihr Strom endet, siehe [Thyristor](thyristor.md).

## Annahmen und Grenzen

- Eine Flanke dauert hier keine Zeit. Ihr Verlust kommt aus Datenblattenergien, ihre Form nur aus [realen Schaltflanken](switching-edges.md).
- Ein Schalter ohne Widerstand in einer Masche nur aus Kondensatoren oder Spannungsquellen wäre ein Kurzschluss. Jouleon meldet einen Fehler; ein kleiner Widerstand hilft.
- Hat ein Spulenstrom keinen Weg mehr, fällt er sofort auf null, und seine Energie gilt als verloren. Ein echtes Bauteil ginge in den Lawinendurchbruch.

## Quellen

- J. Vlach, K. Singhal: Computer Methods for Circuit Analysis and Design, 2nd ed., Van Nostrand Reinhold 1994, ch. 13
