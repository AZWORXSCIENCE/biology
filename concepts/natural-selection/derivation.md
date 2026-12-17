# Mathematical Derivations of Introductory Population Genetics

**Concept ID:** `biology.evolution.natural-selection` | **Version:** `0.1.0`

## 1. Hardy–Weinberg Equilibrium
With gamete frequencies $p_0 = P_0 + \frac{1}{2}H_0$ and $q_0 = 1 - p_0$, random gamete union gives $P_1 = p_0^2, H_1 = 2p_0q_0, Q_1 = q_0^2$, and $p_1 = p_0^2 + p_0(1-p_0) = p_0$, proving exact one-generation invariance.

## 2. Viability Selection and Balancing Equilibrium
With constant viabilities $(w_{AA}, w_{Aa}, w_{aa})$ and mean fitness $\bar{w} = p^2 w_{AA} + 2pq w_{Aa} + q^2 w_{aa} > 0$:
$$p_{t+1} = \frac{p^2 w_{AA} + pq w_{Aa}}{\bar{w}}$$
Under heterozygote advantage ($w_{Aa} > w_{AA}, w_{aa}$), setting $\Delta p = 0$ yields the stable internal equilibrium $p^* = (w_{Aa} - w_{aa}) / (2 w_{Aa} - w_{AA} - w_{aa})$. For $(0.8, 1.0, 0.6)$, $p^* = 2/3 \approx 0.66667$.

## 3. One-Way Gene Flow and Wright–Fisher Drift Variance
One-way migration gives $p' = (1-m)p_{\text{res}} + m p_{\text{mig}}$. Neutral Wright–Fisher sampling $K_{t+1} \sim \text{Binomial}(2N, p_t)$ with $p_{t+1} = K_{t+1}/(2N)$ yields $E[p_{t+1}\mid p_t] = p_t$ and $\operatorname{Var}(p_{t+1}\mid p_t) = p_t(1-p_t)/(2N)$.
