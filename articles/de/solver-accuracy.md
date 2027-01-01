# Genauigkeit und wie man sie prüft

> Ein Ergebnis hat drei Arten von Fehlern: Das Modell lässt etwas weg, die Eingabewerte sind unsicher, und das Lösungsverfahren rundet und nähert. Nur den letzten Fehler steuern die Toleranzen.

## Was berechnet wird

Maße dafür, wie gut ein Ergebnis seine eigenen Gleichungen erfüllt: das Residuum, die Energiebilanz und die Änderung von einer Periode zur nächsten.

## Wie gerechnet wird

**Energiebilanz.** In einer Schaltung muss sich die Energie der Quellen als Wärme oder in Spulen und Kondensatoren wiederfinden. Jouleon summiert sie über das Mittelungsfenster. Was übrig bleibt, ist das Energie-Residuum:

```
P_residual = P_sources − P_dissipated − ΔE_stored / T
```

Es sollte gegenüber den Verlusten sehr klein sein. Die Rechendetails eines simulierten Laufs zeigen es an. Die mittlere Leistung eines Elements ist seine Energie in diesem Fenster geteilt durch T.

**Eingeschwungener Zustand.** Das Residuum ist der größte Unterschied zwischen Anfang und Ende einer Periode, bezogen auf den Wert selbst, aber mindestens auf 1 V oder 1 A. Voreingestellt muss es unter 0,000000001 liegen, und die Verluste zweier aufeinanderfolgender Perioden dürfen sich höchstens um ein Millionstel unterscheiden.

**Schrittweite.** Voreingestellt darf ein Schritt einen Fehler von einem Zehntausendstel des größten Werts haben, siehe [Integration über der Zeit](solver-integration.md).

**Selbst prüfen**

- Halbiere den größten Zeitschritt oder teile die Toleranz durch zehn. Bleiben die Verluste gleich, ist die Rechnung fein genug.
- Rechne ein 2D-Feld mit einem feineren Netz noch einmal. Das Ergebnis sollte sich kaum ändern, siehe [2D-Feldlösung](field-method.md).
- Vergleiche den analytischen Modus mit dem simulierten. Weichen sie ab, suche den Effekt, den nur einer von beiden enthält.
- Rechne eine Zahl von Hand nach, zum Beispiel den Durchlassverlust mit I_rms² · R_DS(on).

**Wie Jouleon selbst geprüft wird.** Jede Formel wird gegen einen Wert getestet, der unabhängig hergeleitet ist: eine geschlossene Lösung, ein veröffentlichtes Beispiel oder ein anderes Programm. Schaltungen werden außerdem mit ngspice und anderen Simulatoren verglichen.

## Annahmen und Grenzen

- Ein kleines Residuum sagt, dass die Gleichungen gut gelöst sind. Es sagt nicht, dass sie deine Hardware beschreiben.
- In der Praxis überwiegen oft die Eingabewerte. Typische Datenblattwerte streuen, und Schaltenergien hängen vom Layout und vom Gate-Treiber ab.
- Jouleon ersetzt weder eine Messung noch eine Zertifizierung.

## Quellen

- Referenzfälle von Jouleon und Vergleich mit anderen Simulatoren: <https://github.com/jouleon/jouleon>
- E. Hairer, S. P. Nørsett, G. Wanner: Solving Ordinary Differential Equations I, 2nd ed., Springer 1993, ch. II.4
