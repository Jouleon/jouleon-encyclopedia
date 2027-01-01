# Ersatzmodell für den Optimierer

> Ein schnelles Ersatzmodell lernt aus wenigen vollständigen Rechnungen, wie das Ergebnis von den Parametern abhängt, und schlägt die nächsten Punkte vor. Jede als Ergebnis gezeigte Zahl stammt aus einer vollständigen Rechnung, nie aus dem Ersatzmodell.

## Was berechnet wird

Der beste Parametersatz mit wenigen vollständigen Rechnungen, nützlich, wenn jede davon eine lange Simulation ist.

## Wie gerechnet wird

- **Start:** Punkte, die gleichmäßig über den ganzen Bereich verteilt sind (Latin Hypercube), werden vollständig berechnet.
- **Lernen:** Eine glatte Funktion wird durch alle Punkte gelegt. Voreingestellt ist eine Interpolation mit radialen Basisfunktionen; wählbar ist auch ein Ensemble kleiner neuronaler Netze.
- **Vorschlagen:** Auf dieser Funktion wird das Minimum gesucht, das kostet fast nichts.
- **Prüfen:** Die aussichtsreichsten Punkte und die, bei denen die Funktion am unsichersten ist, werden vollständig berechnet.
- **Wiederholen,** bis Vorhersage und Rechnung am besten Punkt auf etwa 1 % übereinstimmen, höchstens fünf Runden.

Die Interpolation mit radialen Basisfunktionen und dem Abstand r zu jedem bekannten Punkt:

```
s(x) = Σ w_i · r_i³ + (linearer Anteil)
```

Bei Wandlern mit langer Simulation lernt das Modell die Abweichung der Simulation von den analytischen Formeln. Diese Abweichung ist glatter, deshalb reichen weniger Simulationen.

## Annahmen und Grenzen

- Schätzungen des Ersatzmodells sind als solche gekennzeichnet und dienen nur der Orientierung.
- Bei vielen Parametern oder Sprüngen im Ergebnis sind mehr Punkte nötig.
- Wie bei jedem [Optimierer](optimizer.md) muss der beste gefundene Punkt nicht der beste sein, den es gibt.

## Quellen

- H.-M. Gutmann: A radial basis function method for global optimization, J. Global Optim. 19, 2001
- M. D. McKay, R. J. Beckman, W. J. Conover: A comparison of three methods for selecting values of input variables, Technometrics 21(2), 1979
- M. C. Kennedy, A. O'Hagan: Predicting the output from a complex computer code when fast approximations are available, Biometrika 87(1), 2000
