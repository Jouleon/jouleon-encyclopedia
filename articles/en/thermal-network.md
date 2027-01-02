# Thermal network

> Heat flow is treated like current and temperature rise like voltage. Thermal resistances, heat capacities, heat sources and fixed temperatures form a network that is solved like an electrical circuit.

## What is calculated

The temperature of every node of a thermal network: junction, case, heat sink and the nodes of a network you have drawn yourself.

## How it is calculated

At every node the heat that flows in equals the heat that flows out. With the thermal conductances G = 1/R_th this is a linear system of equations:

```
G · (T − T_a) = P
```

P is the heat that the semiconductors, resistors and heat sources feed in.

**From the data sheet.** Most data sheets give the thermal impedance as a sum of exponential terms (Foster form):

```
Z_th(t) = Σ R_i · (1 − exp(−t/τ_i))
```

These terms have no physical places. When a heat sink is connected, Jouleon converts them to a Cauer ladder. Its nodes are temperatures, so the ladder can be continued with the heat sink. They need not match single layers of the part.

**Drawn network.** The symbol for the losses of a part feeds the loss of a semiconductor or of a resistor into the node to which it is connected. Several parts can heat the same node or the same heat sink and then warm each other. Further nodes can have thermal resistances, heat capacities, constant heat sources and fixed temperatures.

In the steady state the heat capacities have no influence. They decide how fast the temperatures follow, see [temperature over time](temperature-course.md).

## Assumptions and limits

- The resistances do not depend on the temperature. Natural convection and radiation in reality get better with a higher temperature.
- The heat flows only along the drawn paths. Heating of neighbours that is not drawn is missing.
- A resistor heats the network only with this symbol. The heat of inductors and capacitors is not part of the drawn network.
- Every node needs a path to ambient or to a fixed temperature.

## Sources

- Infineon AN2008-03: Thermal equivalent circuit models
- A. Wintrich et al.: Application Manual Power Semiconductors, 2nd ed., SEMIKRON 2015
