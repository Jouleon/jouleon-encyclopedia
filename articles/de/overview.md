# So rechnet Jouleon

> Jede Zahl kommt aus dem Rechenkern, nie vom KI-Assistenten. Welcher Weg gilt, hängt von der Seite und vom Simulationsmodus ab: geschlossene Formeln, eine Simulation der Schaltung, ein Lastprofil oder eine 2D-Feldlösung.

## Was berechnet wird

Jouleon berechnet Verluste, Temperaturen, Zeitverläufe, Störaussendung und Felder der Leistungselektronik. Das Buch-Symbol neben einem Ergebnis öffnet den Artikel zu der Rechnung, aus der es stammt.

## Wie gerechnet wird

Für einen Wandler gibt es vier Simulationsmodi:

- **Analytisch** (Modus 1): Geschlossene Formeln für die Ströme eines idealen Wandlers ergeben die Verluste. Das dauert bei den meisten Wandlern Mikrosekunden und ist der beste Einstieg. Jeder Wandler hat einen eigenen Artikel, zum Beispiel [Tiefsetzsteller](buck.md) oder [Drehstrom-Wechselrichter](b6-inverter.md).
- **Schaltend** (Modus 2): Die Schaltung wird Periode für Periode integriert, bis sie sich wiederholt, siehe [eingeschwungener Zustand](steady-state.md).
- **Shooting** (Modus 3): Das Newton-Verfahren sucht den eingeschwungenen Zustand direkt. Das Ergebnis ist dasselbe wie in Modus 2, meist viel schneller.
- **Lastprofil** (Modus 4): Der Arbeitspunkt ändert sich über die Zeit, und die Wärmekapazitäten bestimmen, wie schnell die Sperrschichten folgen, siehe [Lastprofil und Lebensdauer](mission-lifetime.md).

In allen Modi hängen die Verluste von der Sperrschichttemperatur ab und die Sperrschichttemperatur von den Verlusten. Jouleon löst beides gemeinsam, siehe [Sperrschichttemperatur](junction-temperature.md).

Eine eigene Schaltung wird immer simuliert, ebenso jede Schaltung in der Android-App, siehe [Zeitverlauf](transient.md) und [Verluste aus Zeitverläufen](losses-from-waveforms.md). Induktivitäten, Widerstände und Wirbelströme einer Geometrie kommen aus einer [2D-Feldlösung](field-method.md).

Wie die Gleichungen dahinter gelöst werden, beschreibt die Rubrik Lösungsverfahren, angefangen bei [vom Schaltplan zum Gleichungssystem](solver-equations.md). Wie genau das ist, steht unter [Genauigkeit](solver-accuracy.md).

Der Assistent startet diese Rechnungen nur und erklärt die Ergebnisse. Er rechnet nicht selbst.

## Annahmen und Grenzen

- Ein Ergebnis ist nur so gut wie seine Daten. Werte von Bauteilen mit dem Namen `example-...` sind Beispiele und stammen nicht aus einem Datenblatt.
- Jedes Modell lässt etwas weg. Was das ist, steht in jedem Artikel unter „Annahmen und Grenzen“.
- Eine Simulation ersetzt keine Messung. Kein Ergebnis sagt aus, dass ein Produkt eine Norm einhält.

## Quellen

- Rechenkern von Jouleon: <https://github.com/jouleon/jouleon-core>
- Feldlöser von Jouleon: <https://github.com/jouleon/jouleon-fem2d>
