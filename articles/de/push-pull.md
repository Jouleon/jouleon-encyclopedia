# Gegentaktwandler, analytisch

> Zwei Primärschalter arbeiten abwechselnd an einem Übertrager mit Mittelanzapfung, und die Ausgangsspule sieht die doppelte Schaltfrequenz. Eingeschaltet wird gegen die Eingangsspannung, ausgeschaltet gegen die doppelte. Die Streuinduktivität senkt die Einschaltenergie.

## Was berechnet wird

Tastgrad, Ströme, Halbleiterverluste, Klemmverlust durch die Streuenergie und Sperrschichttemperaturen eines Gegentaktwandlers im nicht lückenden Betrieb.

## Wie gerechnet wird

Mit dem Übersetzungsverhältnis n = N_p/N_s einer Primärhälfte zu einer Sekundärhälfte (D < 0,5 je Schalter):

```
D = n · V_out / (2 · V_in)          (D < 0,5 je Schalter)
I_rms,S² = D · (I_out² + ΔI²/12) / n²
I_avg,R = I_out / 2
I_rms,R² = (I_out² + ΔI²/12) · (D + (0,5 − D)/2)
```

S ist ein Schalter, R ein Gleichrichter. Sind beide Schalter aus, teilen sich die zwei Gleichrichter den Spulenstrom.

**Schalten.** Ein Schalter schaltet bei I_valley/n gegen V_in ein und bei I_peak/n aus. Die Ausschaltenergie wird auf 2 · V_in skaliert, weil die Streuinduktivität das Drain über V_in treibt. Der Laststrom erreicht den Schalter durch die Streuinduktivität, das senkt E_on, siehe [Schaltenergien](switching-energy.md). Ein Gleichrichter schaltet beim halben Talstrom gegen 2 · V_in/n ab.

**Klemmung.** Die Energie der Streuinduktivität geht bei jedem Ausschalten in die Klemmung.

Die Verluste werden gemeinsam mit der [Sperrschichttemperatur](junction-temperature.md) gelöst.

## Annahmen und Grenzen

- Idealer Übertrager: kein Magnetisierungsstrom, Streuung nur in der Einschaltenergie und im Klemmverlust.
- Der Strom der Ausgangsspule darf nicht null werden.
- Der Faktor für die Streuinduktivität ist eine Schätzung.

## Quellen

- R. W. Erickson, D. Maksimović: Fundamentals of Power Electronics, 3rd ed., Springer 2020, ch. 6
