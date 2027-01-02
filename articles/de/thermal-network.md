# Wärmenetz

> Wärmestrom wird wie elektrischer Strom behandelt und Temperaturerhöhung wie Spannung. Wärmewiderstände, Wärmekapazitäten, Wärmequellen und feste Temperaturen bilden ein Netz, das wie eine elektrische Schaltung gelöst wird.

## Was berechnet wird

Die Temperatur jedes Knotens eines Wärmenetzes: Sperrschicht, Gehäuse, Kühlkörper und die Knoten eines selbst gezeichneten Netzes.

## Wie gerechnet wird

An jedem Knoten fließt so viel Wärme hinein wie hinaus. Mit den Wärmeleitwerten G = 1/R_th ist das ein lineares Gleichungssystem:

```
G · (T − T_a) = P
```

P ist die Wärme, die Halbleiter, Widerstände und Wärmequellen einspeisen.

**Aus dem Datenblatt.** Die meisten Datenblätter geben die thermische Impedanz als Summe von Exponentialgliedern an (Foster-Form):

```
Z_th(t) = Σ R_i · (1 − exp(−t/τ_i))
```

Diese Glieder haben keinen Ort. Wird ein Kühlkörper angeschlossen, rechnet Jouleon sie in eine Cauer-Kette um. Deren Knoten sind Temperaturen, deshalb lässt sich die Kette mit dem Kühlkörper fortsetzen. Einzelnen Schichten des Bauteils müssen sie nicht entsprechen.

**Gezeichnetes Netz.** Das Symbol für die Verluste eines Bauteils speist den Verlust eines Halbleiters oder eines Widerstands in den Knoten ein, mit dem es verbunden ist. Mehrere Bauteile können denselben Knoten oder denselben Kühlkörper heizen und erwärmen sich dann gegenseitig. Weitere Knoten können Wärmewiderstände, Wärmekapazitäten, konstante Wärmequellen und feste Temperaturen haben.

Im eingeschwungenen Zustand haben die Wärmekapazitäten keinen Einfluss. Sie bestimmen, wie schnell die Temperaturen folgen, siehe [Temperaturverlauf](temperature-course.md).

## Annahmen und Grenzen

- Die Widerstände hängen nicht von der Temperatur ab. Freie Konvektion und Strahlung werden in Wirklichkeit mit steigender Temperatur besser.
- Die Wärme fließt nur über die gezeichneten Wege. Eine nicht gezeichnete Erwärmung durch Nachbarn fehlt.
- Ein Widerstand heizt das Netz nur mit diesem Symbol. Die Wärme von Spulen und Kondensatoren gehört nicht zum gezeichneten Netz.
- Jeder Knoten braucht einen Weg zur Umgebung oder zu einer festen Temperatur.

## Quellen

- Infineon AN2008-03: Thermal equivalent circuit models
- A. Wintrich et al.: Application Manual Power Semiconductors, 2nd ed., SEMIKRON 2015
