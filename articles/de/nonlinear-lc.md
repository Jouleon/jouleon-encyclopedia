# Sättigende Spulen und spannungsabhängige Kondensatoren

> Statt eines festen L oder C gilt die Kennlinie aus dem Datenblatt. Jouleon integriert Fluss und Ladung statt Induktivität und Kapazität, deshalb stimmen Voltsekunden und Amperesekunden immer.

## Was berechnet wird

Die Zeitverläufe einer Schaltung mit einer Spule, deren Induktivität mit dem Strom fällt, oder mit einem Kondensator, dessen Kapazität mit der Spannung fällt.

## Wie gerechnet wird

```
v = dψ/dt        ψ = ψ(i)
i = dq/dt        q = q(v)
```

ψ ist der verkettete Fluss, q die Ladung. Beide Kennlinien sind Tabellen mit Geraden zwischen den Punkten. Innerhalb eines Stücks verhält sich das Bauteil wie ein lineares L oder C, deshalb wird jeder Zeitschritt exakt gelöst.

Es gibt zwei Arten von Datenblattwerten, und es kommt darauf an, welche du eingibst:

- **Differenzielle** Induktivität dψ/di: mit kleinem Wechselstrom bei einem Vormagnetisierungsstrom gemessen. Die meisten Datenblattkurven sind von dieser Art.
- **Scheinbare** Induktivität ψ/i: der Wert aus einer Feldrechnung des ganzen Flusses.

Bei Keramikkondensatoren ist die Kurve über der Gleichspannung die differenzielle Kapazität dq/dv.

## Annahmen und Grenzen

- Keine Hysterese und kein Kernverlust im Zeitverlauf. Kernverluste kommen nachträglich dazu, siehe [Spulenverluste](inductor-losses.md).
- Hinter dem letzten Punkt der Tabelle geht die letzte Steigung weiter. Gib Punkte bis zum größten Strom ein.
- Die EMV-Analyse nutzt den Wert im eingeschwungenen Zustand und behandelt das Bauteil dort als linear.

## Quellen

- L. O. Chua, C. A. Desoer, E. S. Kuh: Linear and Nonlinear Circuits, McGraw-Hill 1987, ch. 6
