# Sperrwandler, analytisch

> Der Magnetisierungsstrom wird für die ideale Schaltung mit Streuinduktivität und Klemmung exakt berechnet, im lückenden und nicht lückenden Betrieb. Daraus kommen die Verluste von Schalter und Gleichrichter und die Energie, die die Klemmung bei jedem Ausschalten aufnimmt.

## Was berechnet wird

Betriebsart, Tastgrad, Ströme, Halbleiterverluste, Klemmverlust und Sperrschichttemperaturen eines Sperrwandlers mit RCD-Klemmung.

## Wie gerechnet wird

Mit dem Übersetzungsverhältnis n = N_p/N_s, der Hauptinduktivität L_m, der Streuinduktivität L_lk, der zurückgespiegelten Spannung V_r = n · V_out, k = L_m/(L_m + L_lk) und der Periode T:

```
D_eff = V_r / (k · V_in + V_r)
ΔI = V_in · D_eff · T / (L_m + L_lk)
```

Das sind die Werte für den nicht lückenden Betrieb. Der mittlere Magnetisierungsstrom folgt aus der Ladungsbilanz des Ausgangs. Im lückenden Betrieb verlässt die Magnetisierungsenergie des Spitzenstroms in jeder Periode den Kern ganz, zum Ausgang und zu einem Teil in die Klemmung.

**Klemmung.** Bei jedem Ausschalten fließt die Energie der Streuinduktivität zusammen mit einem Teil der Magnetisierungsenergie in die Klemmung:

```
E_cl = ½ · L_lk · I_pk² · V_cl / (V_cl − V_r)
P_cl = f_sw · E_cl
```

**Schalter.** Durchlass aus dem exakten Effektivstrom. Er schaltet bei I_pk gegen V_in + V_cl aus. Im nicht lückenden Betrieb schaltet er beim Talstrom ein, und die Streuinduktivität senkt E_on, siehe [Schaltenergien](switching-energy.md). Die Energie ½ · C_oss · V² der Ausgangskapazität kommt hinzu, soweit E_off sie nicht schon enthält.

**Gleichrichter.** Durchlassverlust aus dem Mittelwert I_out und dem Effektivwert des Sekundärstroms. Im nicht lückenden Betrieb kommt die Sperrverzögerungsenergie dazu.

## Annahmen und Grenzen

- Feste Eingangs-, Ausgangs- und Klemmspannung.
- E_on mit Streuinduktivität ist eine Schätzung. E_rec gehört zum di/dt des Datenblatts.
- Im lückenden Betrieb wird angenommen, dass der Schalter bei V_in einschaltet. Einschalten im Tal der Schwingung verliert weniger.
- Verluste des Übertragers sind nicht enthalten.

## Quellen

- R. W. Erickson, D. Maksimović: Fundamentals of Power Electronics, 3rd ed., Springer 2020, ch. 5 and 6
