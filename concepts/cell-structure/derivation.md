# Mathematical Derivations of Cellular Geometry and Diffusion Scaling

**Concept ID:** `biology.cell.cell-structure` | **Version:** `0.1.0`

## 1. Spherical Surface-Area-to-Volume Scaling

Model an idealized smooth spherical cell of radius $r > 0$ (in um). Its surface area and volume are $A_{\text{sphere}} = 4\pi r^2$ (um^2) and $V_{\text{sphere}} = \frac{4}{3}\pi r^3$ (um^3). Dividing surface area by volume yields:

$$\frac{A_{\text{sphere}}}{V_{\text{sphere}}} = \frac{4\pi r^2}{\frac{4}{3}\pi r^3} = \frac{3}{r}$$

Dimensional check: $\mu\text{m}^2 / \mu\text{m}^3 = \mu\text{m}^{-1}$. Increasing $r$ by a factor of 20 (from 0.5 um to 10 um) cuts the SA:V ratio twentyfold from 6.0 /um to 0.3 /um.

## 2. Cylindrical Geometry and Equal-Volume Elongation Gain

Model a rod-shaped or filamentous cell as a right circular cylinder of cross-sectional radius $r > 0$ and length $L > 0$, including both circular end-caps:

$$A_{\text{cyl}} = 2\pi r^2 + 2\pi r L, \qquad V_{\text{cyl}} = \pi r^2 L \implies \frac{A_{\text{cyl}}}{V_{\text{cyl}}} = \frac{2}{L} + \frac{2}{r}$$

Equating $V_{\text{sphere}} = V_{\text{cyl}}$ gives the equivalent sphere radius $r_{\text{eq}} = (3 r^2 L / 4)^{1/3}$. For $r = 1.0\text{ }\mu\text{m}$ and $L = 100.0\text{ }\mu\text{m}$, $V = 100\pi \approx 314.159\text{ }\mu\text{m}^3$, $r_{\text{eq}} = 75^{1/3} \approx 4.21716\text{ }\mu\text{m}$, $\text{SA:V}_{\text{sphere}} \approx 0.71138\text{ }\mu\text{m}^{-1}$, and $\text{SA:V}_{\text{cyl}} = 2.02\text{ }\mu\text{m}^{-1}$ (gain factor $2.83956\times$).

## 3. Three-Dimensional Passive Diffusion Timescale

From the 3D Einstein–Smoluchowski relation $\langle \Delta r^2 \rangle = 6 D t$, setting $\sqrt{\langle \Delta r^2 \rangle} = r$ yields:

$$\tau_{\text{diff}} = \frac{r^2}{6 D}$$

Dimensional check: $\mu\text{m}^2 / (\mu\text{m}^2 \cdot \text{s}^{-1}) = \text{s}$. Increasing $r$ by a factor of 2000 (from $0.5$ to $1000\text{ }\mu\text{m}$ at $D = 100\text{ }\mu\text{m}^2/\text{s}$) inflates passive transit time by $4 \times 10^6$, from $4.17 \times 10^{-4}\text{ s}$ to $1666.67\text{ s}$.
