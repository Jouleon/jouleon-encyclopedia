# Jouleon-Enzyklopädie

Wie jede Rechnung von Jouleon funktioniert. [English](../en/README.md)

## Grundlagen

- [So rechnet Jouleon](overview.md)
- [Wirkungsgrad und Leistungsbilanz](efficiency.md)

## Verluste

- [Verluste im MOSFET](mosfet-losses.md)
- [Verluste in IGBT und Diode](igbt-diode-losses.md)
- [Schaltenergien: wann und wie viel](switching-energy.md)
- [Verluste aus simulierten Zeitverläufen](losses-from-waveforms.md)
- [Reale Schaltflanken und Doppelpulstest](switching-edges.md)
- [Ausgangskondensator: Welligkeit und Verlust](output-capacitor.md)
- [Verluste und Temperaturen in der Android-App](android-losses.md)

## Wandler

- [Tiefsetzsteller, analytisch](buck.md)
- [Halbbrücke, analytisch](half-bridge.md)
- [Hochsetzsteller, analytisch](boost.md)
- [Sperrwandler, analytisch](flyback.md)
- [Gegentaktwandler, analytisch](push-pull.md)
- [Vollbrücke mit Phasenverschiebung, analytisch](full-bridge.md)
- [Dual Active Bridge, analytisch](dab.md)
- [Resonanzwandler CLLC und CLL, analytisch](resonant.md)
- [Drehstrom-Wechselrichter (B6), analytisch](b6-inverter.md)

## Wärme und Temperatur

- [Sperrschichttemperatur](junction-temperature.md)
- [Wärmenetz](thermal-network.md)
- [Temperaturverlauf](temperature-course.md)

## Schaltung und Regelung

- [Gleichstrom-Arbeitspunkt](dc-operating-point.md)
- [Zeitverlauf](transient.md)
- [Eingeschwungener Zustand: Schaltend und Shooting](steady-state.md)
- [Wechselstromanalyse (Bode-Diagramm)](ac-analysis.md)
- [Frequenzgang eines geschalteten Wandlers](frequency-response.md)
- [Regler in der Simulation](digital-control.md)
- [Regler auslegen](controller-design.md)
- [Sättigende Spulen und spannungsabhängige Kondensatoren](nonlinear-lc.md)
- [Thyristorgleichrichter und Zündwinkel](thyristor.md)
- [Spektrum, Verzerrung und Leistung](spectrum-power.md)

## Magnetik und passive Bauteile

- [Spulenverluste](inductor-losses.md)
- [Spulenrechner](inductor-design.md)
- [Transformatorrechner](transformer-design.md)
- [Induktivität und Kapazität aus Abmessungen](passive-values.md)
- [Verluste passiver Bauteile in der eigenen Schaltung](passive-losses.md)

## EMV und Netz

- [Leitungsgebundene Störaussendung (150 kHz bis 30 MHz)](conducted-emission.md)
- [EMV-Filter: Auslegung und Einfügedämpfung](emc-filter.md)
- [Gestrahlte Störaussendung (30 MHz bis 300 MHz)](radiated-emission.md)
- [Netzoberschwingungen](mains-harmonics.md)

## 2D-Feld

- [2D-Feldlösung: das Verfahren](field-method.md)
- [Magnetfeld, Induktivität und Wirbelströme](field-magnetic.md)
- [Magnetfeld über der Zeit](field-transient.md)
- [Elektrisches Feld, Kapazität und Strömungsfeld](field-electric.md)
- [Temperaturfeld](field-thermal.md)

## Lösungsverfahren

- [Vom Schaltplan zum Gleichungssystem](solver-equations.md)
- [Lineare Gleichungssysteme lösen](solver-linear.md)
- [Integration über der Zeit](solver-integration.md)
- [Schalter und Dioden: Schaltzeitpunkte finden](solver-events.md)
- [Nichtlineare Gleichungen lösen](solver-newton.md)
- [Genauigkeit und wie man sie prüft](solver-accuracy.md)
- [Der Rechenkern: was bei einem Lauf passiert](kernel-circuit.md)
- [LU-Zerlegung im Detail](kernel-lu.md)
- [Der Feldlöser im Detail](kernel-field.md)

## Auslegung und Auswertung

- [Lastprofil und Lebensdauer](mission-lifetime.md)
- [Parameterlauf und Optimierer](optimizer.md)
- [Ersatzmodell für den Optimierer](surrogate.md)
- [Messkette](measurement-chain.md)
