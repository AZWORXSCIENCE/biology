"""
AZWORXSCIENCE — biology.evolution.natural-selection (v0.1.0)
Deterministic idealized population-genetics models on abstract fictional allele pools.
Standard library only. No biological engineering or experimental selection procedures.
"""

from __future__ import annotations

import math
import random
from typing import Dict, List


def _validate_prob(value: float, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number.")
    val = float(value)
    if not math.isfinite(val) or val < 0.0 or val > 1.0:
        raise ValueError(f"{name} must lie in [0.0, 1.0]. Got {value}.")
    return val


def _validate_nonneg(value: float, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number.")
    val = float(value)
    if not math.isfinite(val) or val < 0.0:
        raise ValueError(f"{name} must be finite and >= 0.0. Got {value}.")
    return val


def hardy_weinberg_genotypes(p: float) -> Dict[str, float]:
    """Compute ideal Hardy-Weinberg genotype frequencies (AA, Aa, aa) for allele A frequency p."""
    p_val = _validate_prob(p, "p")
    q_val = 1.0 - p_val
    return {"p": p_val, "q": q_val, "AA": p_val * p_val, "Aa": 2.0 * p_val * q_val, "aa": q_val * q_val}


def simulate_viability_selection(p0: float, w_aa_dom: float, w_het: float, w_aa_rec: float, generations: int) -> List[float]:
    """Simulate deterministic single-locus viability selection across discrete generations."""
    p = _validate_prob(p0, "p0")
    w_AA, w_Aa, w_aa = _validate_nonneg(w_aa_dom, "w_aa_dom"), _validate_nonneg(w_het, "w_het"), _validate_nonneg(w_aa_rec, "w_aa_rec")
    if isinstance(generations, bool) or not isinstance(generations, int) or generations < 0 or generations > 5000:
        raise ValueError("generations must be an integer between 0 and 5000.")
    trajectory = [p]
    for _ in range(generations):
        q = 1.0 - p
        w_bar = (p * p * w_AA) + (2.0 * p * q * w_Aa) + (q * q * w_aa)
        if w_bar <= 0.0:
            raise ValueError("Mean population fitness w_bar is zero; population is non-viable.")
        p = ((p * p * w_AA) + (p * q * w_Aa)) / w_bar
        trajectory.append(p)
    return trajectory


def one_way_gene_flow(p_resident: float, p_migrant: float, migration_rate_m: float) -> float:
    """Compute post-migration allele frequency p' = (1 - m)*p_res + m*p_mig."""
    p_res = _validate_prob(p_resident, "p_resident")
    p_mig = _validate_prob(p_migrant, "p_migrant")
    m = _validate_prob(migration_rate_m, "migration_rate_m")
    return (1.0 - m) * p_res + m * p_mig


def wright_fisher_drift_variance(p: float, population_n: int) -> float:
    """Compute theoretical single-generation neutral drift variance p*(1-p)/(2*N)."""
    p_val = _validate_prob(p, "p")
    if isinstance(population_n, bool) or not isinstance(population_n, int) or population_n < 1:
        raise ValueError("population_n must be an integer >= 1.")
    return (p_val * (1.0 - p_val)) / (2.0 * population_n)


def simulate_wright_fisher_drift(p0: float, population_n: int, generations: int, seed: int = 42) -> List[float]:
    """Simulate a deterministic seeded neutral Wright-Fisher trajectory for diploid size N."""
    p = _validate_prob(p0, "p0")
    if isinstance(population_n, bool) or not isinstance(population_n, int) or population_n < 1 or population_n > 10000:
        raise ValueError("population_n must be an integer between 1 and 10000.")
    if isinstance(generations, bool) or not isinstance(generations, int) or generations < 0 or generations > 1000:
        raise ValueError("generations must be an integer between 0 and 1000.")
    if isinstance(seed, bool) or not isinstance(seed, int):
        raise TypeError("seed must be an integer.")
    rng = random.Random(seed)
    two_n = 2 * population_n
    trajectory = [p]
    for _ in range(generations):
        if p == 0.0 or p == 1.0:
            trajectory.append(p)
            continue
        p = sum(1 for _ in range(two_n) if rng.random() < p) / two_n
        trajectory.append(p)
    return trajectory


if __name__ == "__main__":
    print(hardy_weinberg_genotypes(0.6))
    print(simulate_viability_selection(0.5, 1.0, 1.0, 0.5, 5))
    print(one_way_gene_flow(0.2, 0.8, 0.1))
    print(simulate_wright_fisher_drift(0.5, 25, 20, seed=42)[-1])
