# Probability Derivations of Mendelian and Polygenic Inheritance

**Concept ID:** `biology.genetics.inheritance` | **Version:** `0.1.0`

## 1. Single-Locus Segregation and Independent Assortment
With equal gamete segregation ($1/2$) and random fertilization, `Gg x Gg` yields $P(GG)=1/4, P(Gg)=1/2, P(gg)=1/4$. For two unlinked loci, independence factorizes the joint distribution: $(3/4 G\_ + 1/4 gg)(3/4 R\_ + 1/4 rr) = 9/16 G\_R\_ + 3/16 G\_rr + 3/16 ggR\_ + 1/16 ggrr$. Generalizing to $n$ heterozygous loci yields $2^n$ gametes, $3^n$ genotypes, and $2^n$ complete-dominance phenotypes.

## 2. Binomial Derivation of Idealized Additive Polygenic Variation
Summing $2n$ independent $\text{Bernoulli}(p)$ haploid plus-allele indicators gives $K \sim \text{Binomial}(2n, p)$:
$$P(K = k) = \binom{2n}{k} p^k (1 - p)^{2n - k}, \qquad \mu = 2np, \qquad \sigma^2 = 2np(1-p)$$
For $n=3, p=0.5$, $P(K=3) = 20/64 = 0.3125$, $\mu = 3.0$, and $\sigma^2 = 1.5$. As $n$ increases, discrete binomial scores converge smoothly toward a continuous normal distribution (`visscher2019fisher`).
