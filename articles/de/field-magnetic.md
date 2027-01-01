# Magnetfeld, Induktivität und Wirbelströme

> Das Magnetfeld folgt aus den Strömen und der Permeabilität der Materialien. Bei Wechselstrom verdrängen Wirbelströme den Strom im Leiter, mit der Frequenz steigt dadurch der Widerstand und sinkt die Induktivität.

## Was berechnet wird

Flussdichte, Induktivitätsmatrix, Gleichstromwiderstand und bei Wechselstrom der Widerstand R_ac(f), die Induktivität L(f) und die Stromdichte in den Leitern. Dazu das Streufeld um eine Anordnung.

## Wie gerechnet wird

Die Unbekannte ist das Vektorpotenzial A senkrecht zum Querschnitt, mit ν = 1/(µ0·µ_r) und der Stromdichte J.

**Gleichstrom:**

```
−div(ν · grad A) = J
L = 2 · W / I²
```

W ist die Energie des Felds. Mit einer B-H-Kurve hängt die Permeabilität vom Feld ab, und das System wird mit dem Newton-Verfahren wiederholt gelöst.

Die Formel für L gilt bei konstanter Permeabilität. Mit einer B-H-Kurve gibt Jouleon die scheinbare Induktivität Ψ/I und die differentielle Induktivität dΨ/dI an, mit der Flussverkettung Ψ.

**Wechselstrom** in einem massiven Leiter mit der Leitfähigkeit σ und der angelegten Feldstärke u:

```
−div(ν · grad A) + j·ω·σ·A = σ · u
J = σ · (u − j·ω·A)
```

u wird so gewählt, dass jeder Leiter seinen vorgegebenen Strom führt. Skin- und Proximity-Effekt ergeben sich von selbst. Der Widerstand kommt aus dem Verlust:

```
R_ac = 2 · P / Î²
```

Die Eindringtiefe zeigt, wie fein das Netz sein muss:

```
δ = √(ρ / (π · f · µ0 · µ_r))
```

**Streufeld.** Die in einer anderen Schleife induzierte Spannung folgt aus der Differenz des Vektorpotenzials an ihren beiden Leitern.

## Annahmen und Grenzen

- Wechselstrom wird mit linearen Materialien und sinusförmigen Größen berechnet.
- Wicklungen aus vielen dünnen Windungen führen eine gleichmäßige Stromdichte. Ihre Wirbelströme sind nicht enthalten.
- Keine Hysterese. Oberhalb des letzten Punkts einer B-H-Kurve wird das Feld extrapoliert.
- Zu Netz und Rand siehe auch [das Verfahren](field-method.md).

## Quellen

- J. Jin: The Finite Element Method in Electromagnetics, 3rd ed., Wiley 2014, sections 4.5, 4.6 and 8.3
- P. P. Silvester, R. L. Ferrari: Finite Elements for Electrical Engineers, 3rd ed., Cambridge University Press 1996
