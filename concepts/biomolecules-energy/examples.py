"""
AZWORXSCIENCE — biology.metabolism.biomolecules-energy (v0.1.0)
Safe, deterministic conceptual bioenergetics and idealized enzyme kinetics models.
Standard library only. Synthetic parameters exclusively; no experimental protocols.
"""

from __future__ import annotations

import math
from typing import Dict

R_KJ_MOL_K: float = 8.31446261815324e-3


def _check_real(value: float, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number.")
    val = float(value)
    if not math.isfinite(val):
        raise ValueError(f"{name} must be finite. Got {value}.")
    return val


def atp_hydrolysis_dg_kj_mol(
    atp_mol_l: float,
    adp_mol_l: float,
    pi_mol_l: float,
    temperature_k: float = 310.15,
    dg0_prime_kj_mol: float = -30.5,
) -> float:
    """Compute actual cellular Delta G (kJ/mol) of ATP hydrolysis at c0 = 1.0 mol/L."""
    atp = _check_real(atp_mol_l, "atp_mol_l")
    adp = _check_real(adp_mol_l, "adp_mol_l")
    pi = _check_real(pi_mol_l, "pi_mol_l")
    t_k = _check_real(temperature_k, "temperature_k")
    dg0 = _check_real(dg0_prime_kj_mol, "dg0_prime_kj_mol")
    if atp <= 0.0 or adp <= 0.0 or pi <= 0.0 or t_k <= 0.0:
        raise ValueError("ATP, ADP, Pi concentrations and temperature_k must be strictly positive (> 0).")
    return dg0 + R_KJ_MOL_K * t_k * math.log((adp * pi) / atp)


def coupled_reaction_dg(dg_target_kj_mol: float, dg_driver_kj_mol: float, n_driver: int = 1) -> Dict[str, object]:
    """Compute net coupled free energy Delta G_net = Delta G_target + n * Delta G_driver."""
    target = _check_real(dg_target_kj_mol, "dg_target_kj_mol")
    driver = _check_real(dg_driver_kj_mol, "dg_driver_kj_mol")
    if isinstance(n_driver, bool) or not isinstance(n_driver, int) or n_driver < 1:
        raise ValueError("n_driver must be an integer >= 1.")
    dg_net = target + n_driver * driver
    return {"delta_g_net_kj_mol": dg_net, "spontaneous": dg_net < 0.0}


def michaelis_menten_velocity(substrate_mmol_l: float, v_max_mmol_l_s: float, km_mmol_l: float) -> float:
    """Compute idealized initial enzymatic reaction velocity v = V_max * [S] / (K_m + [S])."""
    s = _check_real(substrate_mmol_l, "substrate_mmol_l")
    vmax = _check_real(v_max_mmol_l_s, "v_max_mmol_l_s")
    km = _check_real(km_mmol_l, "km_mmol_l")
    if s < 0.0 or vmax <= 0.0 or km <= 0.0:
        raise ValueError("Require substrate >= 0, v_max > 0, and km > 0.")
    return (vmax * s) / (km + s)


if __name__ == "__main__":
    print("Cellular ATP Delta G:", atp_hydrolysis_dg_kj_mol(0.005, 0.0005, 0.005, 310.15, -30.5))
    print("Coupling (+13.8 + 1 ATP):", coupled_reaction_dg(13.8, -30.5, 1))
    print("MM at [S]=Km:", michaelis_menten_velocity(0.5, 2.0, 0.5))
