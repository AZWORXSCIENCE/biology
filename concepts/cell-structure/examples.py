"""
AZWORXSCIENCE — biology.cell.cell-structure (v0.1.0)
Benign, deterministic cellular geometry and passive diffusion scaling calculations.
Standard library only. Synthetic/idealized parameters exclusively.
"""

from __future__ import annotations

import math
from typing import Dict


def _validate_positive_finite(value: float, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number.")
    val = float(value)
    if not math.isfinite(val) or val <= 0.0:
        raise ValueError(f"{name} must be finite and strictly positive (> 0). Got {value}.")
    return val


def spherical_cell_metrics(radius_um: float, diffusion_coeff_um2_s: float = 100.0) -> Dict[str, float]:
    """Compute surface area, volume, SA:V ratio, and 3D diffusion time for a smooth sphere."""
    r = _validate_positive_finite(radius_um, "radius_um")
    d = _validate_positive_finite(diffusion_coeff_um2_s, "diffusion_coeff_um2_s")
    return {
        "radius_um": r,
        "surface_area_um2": 4.0 * math.pi * (r ** 2),
        "volume_um3": (4.0 / 3.0) * math.pi * (r ** 3),
        "sa_to_vol_per_um": 3.0 / r,
        "diffusion_time_s": (r ** 2) / (6.0 * d),
    }


def cylindrical_cell_comparison(radius_um: float, length_um: float) -> Dict[str, float]:
    """Compare a right circular cylindrical cell against an equal-volume sphere."""
    r = _validate_positive_finite(radius_um, "radius_um")
    L = _validate_positive_finite(length_um, "length_um")
    area_cyl = 2.0 * math.pi * (r ** 2) + 2.0 * math.pi * r * L
    vol_cyl = math.pi * (r ** 2) * L
    sa_to_vol_cyl = (2.0 / r) + (2.0 / L)
    r_eq = ((3.0 * (r ** 2) * L) / 4.0) ** (1.0 / 3.0)
    sa_to_vol_sphere = 3.0 / r_eq
    return {
        "surface_area_um2": area_cyl,
        "volume_um3": vol_cyl,
        "sa_to_vol_per_um": sa_to_vol_cyl,
        "equiv_sphere_radius_um": r_eq,
        "equiv_sphere_sa_to_vol_per_um": sa_to_vol_sphere,
        "sa_to_vol_gain_factor": sa_to_vol_cyl / sa_to_vol_sphere,
    }


if __name__ == "__main__":
    for label, rad in [("Prokaryote", 0.5), ("Eukaryote", 10.0), ("Millimeter sphere", 1000.0)]:
        m = spherical_cell_metrics(rad, 100.0)
        print(f"{label} (r={rad} um): SA:V={m['sa_to_vol_per_um']:.4f} /um, tau={m['diffusion_time_s']:.6f} s")
    cyl = cylindrical_cell_comparison(1.0, 100.0)
    print(f"Cylinder (r=1, L=100): SA:V={cyl['sa_to_vol_per_um']:.4f} /um, gain={cyl['sa_to_vol_gain_factor']:.5f}x")
