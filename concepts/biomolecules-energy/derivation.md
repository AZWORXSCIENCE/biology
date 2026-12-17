# Mathematical Derivations of Bioenergetic Coupling and Enzyme Kinetics

**Concept ID:** `biology.metabolism.biomolecules-energy` | **Version:** `0.1.0`

## 1. Non-Standard Cellular Free Energy of ATP Hydrolysis
For $\text{ATP} + \text{H}_2\text{O} \rightleftharpoons \text{ADP} + \text{P}_i$ at constant $T$ and pH 7.0 ($c^\circ = 1\text{ mol/L}$), $Q = ([\text{ADP}][\text{P}_i]) / ([\text{ATP}]\,c^\circ)$ and:
$$\Delta G = \Delta G^{\circ\prime} + R T \ln\left(\frac{[\text{ADP}][\text{P}_i]}{[\text{ATP}]\,c^\circ}\right)$$
With $R = 8.314462618 \times 10^{-3}\text{ kJ mol}^{-1}\text{K}^{-1}$, $[\text{ATP}]=0.005\text{ M}$, $[\text{ADP}]=0.0005\text{ M}$, $[\text{P}_i]=0.005\text{ M}$, $T=310.15\text{ K}$, and $\Delta G^{\circ\prime}=-30.5\text{ kJ/mol}$, $Q = 5\times 10^{-4}$ and $\Delta G = -50.10068\text{ kJ/mol}$.

## 2. Additivity of Coupled Reaction Free Energies
Because $G$ is a state function, coupling a target step to $n \ge 1$ driver turnovers yields $\Delta G_{\text{net}} = \Delta G_{\text{target}} + n \Delta G_{\text{driver}}$. Spontaneity requires $n > -\Delta G_{\text{target}} / \Delta G_{\text{driver}}$.

## 3. Quasi-Steady-State Michaelis–Menten Rate Law
Under Briggs–Haldane quasi-steady state ($d[ES]/dt \approx 0$) for $\text{E} + \text{S} \rightleftharpoons \text{ES} \to \text{E} + \text{P}$ with $[E]_T = [E] + [ES]$, $K_m \equiv (k_{-1} + k_{\text{cat}})/k_1$, and $V_{\max} \equiv k_{\text{cat}}[E]_T$:
$$v = k_{\text{cat}}[ES] = \frac{V_{\max}[S]}{K_m + [S]}$$
At $[S] = K_m$, $v = V_{\max}/2$; at $[S] = 9 K_m$, $v = 0.9 V_{\max}$.
