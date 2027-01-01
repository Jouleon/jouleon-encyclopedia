# Magnetfeld über der Zeit

> Das Magnetfeld wird mit seinen Wirbelströmen Schritt für Schritt über der Zeit berechnet, zusammen mit der Quelle oder Schaltung, die es antreibt. Das zeigt, wie Strom und Feld nach einem Sprung oder Puls in einen Leiter eindringen.

## Was berechnet wird

Strom, Spannung, Verluste und Feld von Leitern und Spulen über der Zeit, für beliebige Verläufe und auch mit einer B-H-Kurve.

## Wie gerechnet wird

In einem Leiter induziert das veränderliche Feld eine Spannung, die dem Strom entgegenwirkt:

```
−div(ν · grad A) + σ · ∂A/∂t = σ · u(t)
```

Die Zeitableitung wird durch die Differenz zum letzten Schritt ersetzt (rückwärtiges Euler-Verfahren) mit dem Schritt h (neuer minus alter Wert):

```
∂A/∂t ≈ (A_new − A_old) / h
```

In jedem Schritt werden Feld und angeschlossene Quelle gemeinsam gelöst, damit der Strom in den Leitern und der in der Quelle gleich sind. Mit einer B-H-Kurve wird das in jedem Schritt wiederholt, bis die Permeabilität zum Feld passt.

## Annahmen und Grenzen

- Das Verfahren ist für jeden Schritt stabil, aber nur erster Ordnung: Ein zu langer Schritt dämpft und verzögert schnelle Änderungen. Halbiere den Schritt zur Kontrolle.
- Das Feld beginnt bei null.
- Wicklungen aus vielen dünnen Windungen führen eine gleichmäßige Stromdichte, ohne Wirbelströme.
- Keine Hysterese.
- Zu Netz und Rand siehe auch [das Verfahren](field-method.md).

## Quellen

- J. Jin: The Finite Element Method in Electromagnetics, 3rd ed., Wiley 2014, ch. 9
- P. Dular et al.: IEEE Trans. Magn. 34(5), 1998 (coupling of circuits with solid and stranded conductors)
