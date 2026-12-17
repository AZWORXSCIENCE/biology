# Evolution and Natural Selection

**Concept ID:** `biology.evolution.natural-selection` | **Version:** `0.1.0` | **Level:** Beginner | **Validation:** `L0`  
**Prerequisite:** `biology.genetics.inheritance`

## 1. Scientific Definition and Learning Objectives

**Biological evolution** is descent with modification across generations, defined quantitatively in **population genetics** as a change in **allele frequencies** within a population's **gene pool** over time (`openstax2018bio2e_ch19`). All numerical simulations model abstract fictional allele pools exclusively, without experimental selection procedures or biological engineering.

## 2. Common Ancestry, Natural Selection, and Adaptation

Shared DNA, a nearly universal genetic code, ribosomal machinery, and formal phylogenetic model-selection tests across conserved proteins corroborate **universal common ancestry** (`theobald2010commonancestry`). **Natural selection** operates in two steps (`gregory2009naturalselection`): random generation of **heritable genetic variation** (mutation and recombination), followed by non-random differential reproductive success (**Darwinian fitness**) producing **adaptation** via directional, stabilizing, diversifying, frequency-dependent, or sexual selection.

## 3. Hardy–Weinberg Equilibrium and Population Mechanisms

Under five null assumptions—no selection, no net mutation, no gene flow, infinite population size, and random mating—an idealized population maintains **Hardy–Weinberg equilibrium (HWE)** (`hardy1908mendelian`, `edwards2008hardyweinberg`): $p + q = 1$ and $p^2 + 2pq + q^2 = 1$. Deviations reflect evolutionary forces:

* **Natural Selection:** $p_{t+1} = (p^2 w_{AA} + pq w_{Aa}) / \bar{w}$. Directional selection ($p_0=0.5, w=(1,1,0.5)$) drives $p$ to $4/7 \approx 0.5714$ (gen 1) and $0.7438$ (gen 5); heterozygote advantage ($p_0=0.2, w=(0.8,1.0,0.6)$) converges toward $p^* = 2/3 \approx 0.6667$.
* **Genetic Drift:** Random finite-population sampling (including bottlenecks and founder effects) has single-generation neutral Wright–Fisher variance $\operatorname{Var}(p_{t+1}\mid p_t) = p_t(1-p_t)/(2N)$ (e.g., $0.005$ at $p=0.5, N=25$).
* **Gene Flow:** One-way migration yields $p' = (1-m)p_{\text{res}} + m p_{\text{mig}}$ (e.g., $p_{\text{res}}=0.2, p_{\text{mig}}=0.8, m=0.1 \implies p'=0.26$).

## 4. Speciation, Lines of Evidence, Misconceptions, and Limitations

**Speciation** splits lineages allopatrically or sympatrically via prezygotic and postzygotic barriers; de Queiroz's **unified species concept** treats species as separately evolving metapopulation lineages (`dequeiroz2007species`, `openstax2018bio2e_ch18`). Five converging lines of evidence support evolution (`ucmp2026evolution`): comparative anatomy, molecular biology, biogeography, the fossil record, and direct observation—including Peter and Rosemary Grant's 30-year study of Darwin's finches (`grant2002finches`).

Key misconceptions to reject: teleology ("evolving because of need"), inheritance of acquired traits (Lamarckism), equating fitness with brute strength, viewing evolution as a ladder of progress, claiming individuals evolve, or calling a scientific theory "just a guess" (`gregory2009naturalselection`). Constant-fitness single-locus models omit fluctuating environments (`grant2002finches`), overlapping generations, spatial structure, and multilocus linkage.
