"""
AZWORXSCIENCE — biology.cell.membrane-transport (v0.1.0)
Deterministic idealized membrane transport calculations using exact 2019 SI constants (BIPM).
"""

from __future__ import annotations

import math
from typing import Dict

R_J_MOL_K: float = 8.31446261815324
F_C_MOL: float = 96485.33212331001


def _check_real(value: float, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number.")
    val = float(value)
    if not math.isfinite(val):
        raise ValueError(f"{name} must be finite. Got {value}.")
    return val


def fick_membrane_flux(permeability_m_s: float, c_out_mol_m3: float, c_in_mol_m3: float) -> float:
    """Compute steady-state net inward passive solute flux J = P * (C_out - C_in) in mol/(m^2*s)."""
    p = _check_real(permeability_m_s, "permeability_m_s")
    c_out = _check_real(c_out_mol_m3, "c_out_mol_m3")
    c_in = _check_real(c_in_mol_m3, "c_in_mol_m3")
    if p < 0.0 or c_out < 0.0 or c_in < 0.0:
        raise ValueError("Permeability and concentrations must be non-negative (>= 0).")
    return p * (c_out - c_in)


def vant_hoff_osmotic_pressure_pa(molarity_mol_l: float, temperature_k: float = 310.15, vant_hoff_i: float = 1.0) -> float:
    """Compute ideal dilute osmotic pressure Pi = i * M * R * T in Pascals (Pa)."""
    m_mol_l = _check_real(molarity_mol_l, "molarity_mol_l")
    t_k = _check_real(temperature_k, "temperature_k")
    i_fac = _check_real(vant_hoff_i, "vant_hoff_i")
    if m_mol_l < 0.0 or t_k <= 0.0 or i_fac <= 0.0:
        raise ValueError("Require molarity >= 0, temperature_k > 0, and vant_hoff_i > 0.")
    return i_fac * (m_mol_l * 1000.0) * R_J_MOL_K * t_k


def electrochemical_transport_dg_kj_mol(
    c_in_mol_l: float,
    c_out_mol_l: float,
    charge_z: int = 0,
    delta_psi_v: float = 0.0,
    temperature_k: float = 310.15,
) -> Dict[str, object]:
    """Compute Delta G_transport (kJ/mol) for inward transfer (outside -> inside)."""
    c_in = _check_real(c_in_mol_l, "c_in_mol_l")
    c_out = _check_real(c_out_mol_l, "c_out_mol_l")
    dpsi = _check_real(delta_psi_v, "delta_psi_v")
    t_k = _check_real(temperature_k, "temperature_k")
    if isinstance(charge_z, bool) or not isinstance(charge_z, int):
        raise TypeError("charge_z must be an integer ionic charge number.")
    if c_in <= 0.0 or c_out <= 0.0 or t_k <= 0.0:
        raise ValueError("Concentrations and temperature_k must be strictly positive (> 0).")
    chem_kj = (R_J_MOL_K * t_k * math.log(c_in / c_out)) / 1000.0
    elec_kj = (charge_z * F_C_MOL * dpsi) / 1000.0
    total_kj = chem_kj + elec_kj
    if total_kj < 0.0:
        mode = "passive_spontaneous_inward"
    elif total_kj > 0.0:
        mode = "active_energy_required_inward"
    else:
        mode = "electrochemical_equilibrium"
    return {
        "chemical_term_kj_mol": chem_kj,
        "electrical_term_kj_mol": elec_kj,
        "delta_g_kj_mol": total_kj,
        "thermodynamic_regime": mode,
    }


if __name__ == "__main__":
    print(fick_membrane_flux(1e-6, 10.0, 2.0))
    print(vant_hoff_osmotic_pressure_pa(0.30, 310.15, 1.0))
    print(electrochemical_transport_dg_kj_mol(10.0, 1.0, 1, -0.070, 310.15))
