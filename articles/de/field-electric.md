# Elektrisches Feld, Kapazität und Strömungsfeld

> Das elektrische Potenzial folgt aus den Spannungen der Leiter und der Permittivität der Isolierung. Die Ladung auf den Leitern ergibt die Kapazitäten. Dieselbe Gleichung mit der Leitfähigkeit ergibt den Widerstand eines flachen Leiters beliebiger Form.

## Was berechnet wird

Feldstärke und Potenzial, die Kapazitätsmatrix mehrerer Leiter und der Widerstand zwischen zwei Kontakten eines flächigen Leiters mit seiner Stromdichte.

## Wie gerechnet wird

**Elektrisches Feld** mit der Permittivität ε = ε0·ε_r und dem Potenzial φ:

```
div(ε · grad φ) = 0        E = −grad φ
```

Ein Leiter nach dem anderen bekommt 1 V, alle anderen 0 V. Die Ladungen auf allen Leitern sind dann eine Spalte der Kapazitätsmatrix:

```
Q_i = Σ C_ij · V_j
```

Die Glieder auf der Diagonalen sind positiv, die anderen negativ. Die Teilkapazität zwischen zwei Leitern i und j ist −C_ij.

**Strömungsfeld** in einer Fläche der Dicke d mit der Leitfähigkeit σ:

```
div(σ · grad φ) = 0        J = −σ · grad φ
R = V / I
```

Ein Kontakt bekommt 1 V, der andere 0 V. Der Strom durch einen Kontakt ergibt den Widerstand.

## Annahmen und Grenzen

- Keine Raumladung und kein Durchschlag: Die Feldstärke wird berechnet, ob die Isolierung sie aushält, wird nicht bewertet.
- Das Strömungsfeld gilt für Gleichstrom, der in der Ebene der Fläche fließt.
- An scharfen Kanten steigt die Feldstärke mit jeder Verfeinerung des Netzes.
- Zu Netz und Rand siehe auch [das Verfahren](field-method.md).

## Quellen

- J. Jin: The Finite Element Method in Electromagnetics, 3rd ed., Wiley 2014, section 4.4
- C. R. Paul: Analysis of Multiconductor Transmission Lines, 2nd ed., Wiley 2008, section 3.2
