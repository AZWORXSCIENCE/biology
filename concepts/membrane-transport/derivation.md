# Mathematical Derivations of Simplified Membrane Transport Models

**Concept ID:** `biology.cell.membrane-transport` | **Version:** `0.1.0`

## 1. Membrane Permeability Form of Fick's First Law
Across a planar homogeneous membrane of thickness $\delta > 0$ with lipid–water partition coefficient $K$ and diffusivity $D_m$, steady-state 1D diffusion $J = -D_m (dC_m/dx)$ integrates linearly to:
$$J = \frac{K D_m}{\delta}(C_{\text{out}} - C_{\text{in}}) = P (C_{\text{out}} - C_{\text{in}})$$
Dimensional check: $(\text{m/s})(\text{mol/m}^3) = \text{mol m}^{-2}\text{s}^{-1}$.

## 2. van 't Hoff Dilute-Solution Osmotic Pressure
Equating solvent chemical potential across an ideal semipermeable membrane yields $\bar{V}_w \Pi = -RT\ln(1 - x_s) \approx RT(i n_s / n_w)$. With $n_w \bar{V}_w \approx V_{\text{solution}}$ and $M = n_s / V_{\text{solution}}$ ($\text{mol/m}^3$):
$$\Pi = i M R T$$
Dimensional check: $(\text{mol/m}^3)(\text{J mol}^{-1}\text{K}^{-1})(\text{K}) = \text{J/m}^3 = \text{Pa}$.

## 3. Electrochemical Gibbs Free Energy of Transport
Subtracting extracellular from intracellular electrochemical potential ($\tilde{\mu}_k^\alpha = \mu_k^\circ + RT\ln C_k^\alpha + zF\psi^\alpha$) gives:
$$\Delta G_{\text{transport}} = R T \ln\left(\frac{C_{\text{in}}}{C_{\text{out}}}\right) + z F \Delta\psi$$
Setting $\Delta G_{\text{transport}} = 0$ recovers the Nernst equilibrium potential $\Delta\psi_{\text{eq}} = -(RT/(zF))\ln(C_{\text{in}}/C_{\text{out}})$.
