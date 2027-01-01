# Temperaturfeld

> Wärme fließt von den Stellen, an denen Verluste entstehen, zu den gekühlten Rändern. Die Temperatur im Querschnitt folgt aus der Wärmeleitfähigkeit der Materialien, im eingeschwungenen Zustand oder über der Zeit. Die Verluste können direkt aus der Wirbelstromrechnung kommen.

## Was berechnet wird

Die Temperatur an jedem Punkt eines Querschnitts, die höchste Temperatur und die Wärme, die über jeden Rand abfließt.

## Wie gerechnet wird

Mit der Wärmeleitfähigkeit λ, der Wärmekapazität je Volumen ρc und der Wärmequelle q, erst stationär, dann über der Zeit:

```
stationär:      −div(λ · grad T) = q
über der Zeit:  ρc · ∂T/∂t − div(λ · grad T) = q(t)
```

Drei Arten von Rändern sind möglich:

- eine feste Temperatur, zum Beispiel ein Kühlkörper,
- Konvektion mit dem Wärmeübergangskoeffizienten h,
- kein Wärmestrom (isoliert oder symmetrisch). Das gilt überall, wo nichts gesetzt ist.

```
Wärmestrom je Fläche = h · (T − T_amb)
```

**Kopplung.** Die Verlustdichte aus der [Wirbelstromrechnung](field-magnetic.md) kann als Quelle dienen. Weil der Widerstand von Kupfer mit der Temperatur steigt, werden beide Rechnungen wiederholt, bis sie zusammenpassen.

Jouleon vergleicht die erzeugte mit der abfließenden Wärme. Im eingeschwungenen Zustand müssen beide gleich sein.

## Annahmen und Grenzen

- h gibst du ein. Die Strömung von Luft oder Wasser wird nicht berechnet, und h ist oft der unsicherste Wert.
- Strahlung ist nur enthalten, soweit du sie in h einrechnest.
- Zwei Dimensionen: Ein Wärmestrom entlang des Leiters kommt nicht vor.
- Übergangswiderstände zwischen Schichten brauchen eine eigene dünne Schicht.

## Quellen

- F. P. Incropera, D. P. DeWitt: Fundamentals of Heat and Mass Transfer, 6th ed., Wiley 2007
- V. Thomée: Galerkin Finite Element Methods for Parabolic Problems, 2nd ed., Springer 2006
