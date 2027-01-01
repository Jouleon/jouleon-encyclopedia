# Spulenverluste

> Der Kernverlust folgt aus dem Flusshub mit den Steinmetz-Parametern des Materials, der Wicklungsverlust aus jeder Harmonischen des Stroms mit ihrem eigenen Wechselstromwiderstand. Beide hängen von der Temperatur der Spule ab, die mitgelöst wird.

## Was berechnet wird

Kernverlust, Wicklungsverlust und Temperatur der Filterspule eines Wandlers, im analytischen Modus und in den simulierten Modi.

## Wie gerechnet wird

**Flussdichte** aus dem Spulenstrom, mit N Windungen und dem Kernquerschnitt A_e:

```
B(t) = L · i(t) / (N · A_e)
```

**Kernverlust** mit der verbesserten verallgemeinerten Steinmetz-Gleichung (iGSE), die auch für dreieckförmige Verläufe gilt. V_e ist das Kernvolumen, ΔB die Flussdichte von Spitze zu Spitze:

```
P_v = (1/T) · ∫ k_i · |dB/dt|^α · ΔB^(β−α) dt
P_core = P_v · V_e
```

k, α und β sind die Steinmetz-Parameter P_v = k · f^α · B̂^β für einen Sinus; k_i folgt daraus.

**Wicklungsverlust** aus dem Gleichstrom und allen Harmonischen h:

```
R_dc(T) = R_dc,20 · (1 + 0.00393 · (T − 20 °C))
P_cu = R_dc(T) · (I_dc² + Σ I_h² · F_R(h · f_sw))
```

F_R ist das Verhältnis von Wechselstrom- zu Gleichstromwiderstand. Es kommt aus der Formel von Dowell für Lagen, aus einer Tabelle oder aus einer [2D-Feldlösung](field-magnetic.md).

Mit einem Wärmewiderstand wird die Temperatur gemeinsam mit den Verlusten gelöst.

## Annahmen und Grenzen

- Die Steinmetz-Parameter gelten nur in ihrem Bereich von Frequenz, Flussdichte und Temperatur. Außerhalb erscheint ein Hinweis.
- Ein Gleichstrom magnetisiert den Kern vor und erhöht seinen Verlust. Das ist hier nicht enthalten; ist er groß, erscheint ein Hinweis.
- In den simulierten Modi folgen die Verluste aus dem simulierten Strom und wirken nicht auf ihn zurück.
- Die Formel von Dowell kennt das Streufeld eines Luftspalts nicht, das nahe Windungen stark erwärmen kann.

## Quellen

- K. Venkatachalam, C. R. Sullivan, T. Abdallah, H. Tacca: Accurate prediction of ferrite core loss with nonsinusoidal waveforms using only Steinmetz parameters, IEEE COMPEL 2002
- P. L. Dowell: Effects of eddy currents in transformer windings, Proc. IEE 113(8), 1966
