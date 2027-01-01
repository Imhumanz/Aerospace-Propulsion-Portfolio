"""Ideal, calorically-perfect-gas nozzle relations.

These functions are educational analysis tools, not hardware design guidance.
All pressures are absolute; temperatures are kelvin; velocities are m/s.
"""
from __future__ import annotations

import math


def _validate_gamma(gamma: float) -> None:
    if gamma <= 1.0:
        raise ValueError("Specific heat ratio gamma must be greater than 1.")


def area_mach(mach: float, gamma: float) -> float:
    """Return A/A* for a given Mach number and specific heat ratio."""
    _validate_gamma(gamma)
    if mach <= 0:
        raise ValueError("Mach number must be positive.")
    term = (2.0 / (gamma + 1.0)) * (1.0 + (gamma - 1.0) * mach**2 / 2.0)
    exponent = (gamma + 1.0) / (2.0 * (gamma - 1.0))
    return (term**exponent) / mach


def pressure_ratio(mach: float, gamma: float) -> float:
    """Return static-to-stagnation pressure ratio p/p0."""
    _validate_gamma(gamma)
    if mach < 0:
        raise ValueError("Mach number cannot be negative.")
    return (1.0 + (gamma - 1.0) * mach**2 / 2.0) ** (-gamma / (gamma - 1.0))


def ideal_exit_velocity(t0_k: float, mach_exit: float, gamma: float,
                        gas_constant: float) -> float:
    """Return ideal exit speed from stagnation temperature and exit Mach."""
    _validate_gamma(gamma)
    if t0_k <= 0 or gas_constant <= 0 or mach_exit < 0:
        raise ValueError("Temperature and gas constant must be positive; Mach nonnegative.")
    t_exit = t0_k / (1.0 + (gamma - 1.0) * mach_exit**2 / 2.0)
    return mach_exit * math.sqrt(gamma * gas_constant * t_exit)
