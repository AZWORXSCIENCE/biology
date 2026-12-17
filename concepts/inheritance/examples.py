"""
AZWORXSCIENCE — biology.genetics.inheritance (v0.1.0)
Deterministic discrete Mendelian probability and additive polygenic models
using the fictional plant Lumiflora ficta (G/g petal glow, R/r leaf margin).
Standard library only. No personalized human genetic predictions.
"""

from __future__ import annotations

import math
from typing import Dict


def _canonical_pair(a: str, b: str) -> str:
    return "".join(sorted((a, b), key=lambda ch: (ch.islower(), ch)))


def _validate_single_locus(genotype: str, dominant: str, recessive: str) -> str:
    if not isinstance(genotype, str) or len(genotype) != 2:
        raise ValueError(f"Genotype must be a 2-character diploid string (e.g. '{dominant}{recessive}').")
    allowed = {dominant, recessive}
    if any(ch not in allowed for ch in genotype):
        raise ValueError(f"Invalid alleles in '{genotype}'; allowed: {sorted(allowed)}.")
    return genotype


def monohybrid_cross_lumiflora(parent1: str, parent2: str, dominance_mode: str = "complete") -> Dict[str, Dict[str, float]]:
    """Compute exact genotype and phenotype probabilities for Lumiflora ficta Locus 1 (G/g)."""
    p1 = _validate_single_locus(parent1, "G", "g")
    p2 = _validate_single_locus(parent2, "G", "g")
    if dominance_mode not in {"complete", "incomplete", "codominant"}:
        raise ValueError("dominance_mode must be 'complete', 'incomplete', or 'codominant'.")
    geno_probs: Dict[str, float] = {}
    for a in p1:
        for b in p2:
            g = _canonical_pair(a, b)
            geno_probs[g] = geno_probs.get(g, 0.0) + 0.25
    pheno_probs: Dict[str, float] = {}
    for g, prob in geno_probs.items():
        if dominance_mode == "complete":
            ph = "bright_glow" if "G" in g else "no_glow"
        elif dominance_mode == "incomplete":
            ph = "bright_glow" if g == "GG" else ("dim_intermediate_glow" if g == "Gg" else "no_glow")
        else:
            ph = "cyan_spots" if g == "GG" else ("cyan_and_amber_spots" if g == "Gg" else "amber_spots")
        pheno_probs[ph] = pheno_probs.get(ph, 0.0) + prob
    return {"genotypes": geno_probs, "phenotypes": pheno_probs}


def dihybrid_cross_lumiflora(parent1: str, parent2: str) -> Dict[str, float]:
    """Compute exact complete-dominance phenotype probabilities for unlinked loci G/g and R/r."""
    if not isinstance(parent1, str) or not isinstance(parent2, str) or len(parent1) != 4 or len(parent2) != 4:
        raise ValueError("Dihybrid genotypes must be 4-character strings (e.g. 'GgRr').")
    g1, r1 = _validate_single_locus(parent1[:2], "G", "g"), _validate_single_locus(parent1[2:], "R", "r")
    g2, r2 = _validate_single_locus(parent2[:2], "G", "g"), _validate_single_locus(parent2[2:], "R", "r")
    locus_g = monohybrid_cross_lumiflora(g1, g2, "complete")["phenotypes"]
    locus_r: Dict[str, float] = {}
    for a in r1:
        for b in r2:
            ph = "round_leaf" if ("R" in (a, b)) else "notched_leaf"
            locus_r[ph] = locus_r.get(ph, 0.0) + 0.25
    return {f"{pg}+{pr}": prob_g * prob_r for pg, prob_g in locus_g.items() for pr, prob_r in locus_r.items()}


def polygenic_additive_distribution(n_loci: int, p_plus: float = 0.5) -> Dict[str, object]:
    """Compute Binomial(2*n_loci, p_plus) distribution, mean, and variance for additive loci."""
    if isinstance(n_loci, bool) or not isinstance(n_loci, int) or n_loci < 1 or n_loci > 20:
        raise ValueError("n_loci must be an integer between 1 and 20.")
    if isinstance(p_plus, bool) or not isinstance(p_plus, (int, float)):
        raise TypeError("p_plus must be a real number.")
    p = float(p_plus)
    if not math.isfinite(p) or p < 0.0 or p > 1.0:
        raise ValueError("p_plus must lie in [0.0, 1.0].")
    copies = 2 * n_loci
    pmf = {str(k): math.comb(copies, k) * (p ** k) * ((1.0 - p) ** (copies - k)) for k in range(copies + 1)}
    return {"n_loci": n_loci, "haploid_copies": copies, "mean": copies * p, "variance": copies * p * (1.0 - p), "pmf": pmf}


if __name__ == "__main__":
    print(monohybrid_cross_lumiflora("Gg", "Gg", "complete"))
    print(dihybrid_cross_lumiflora("GgRr", "GgRr"))
    print(polygenic_additive_distribution(3, 0.5))
