"""Basic idealized rocket performance bookkeeping."""
from __future__ import annotations

G0_M_S2 = 9.80665


def specific_impulse(thrust_n: float, mass_flow_kg_s: float) -> float:
    """Return Isp in seconds from thrust and total propellant mass flow."""
    if thrust_n < 0 or mass_flow_kg_s <= 0:
        raise ValueError("Thrust must be nonnegative and mass flow must be positive.")
    return thrust_n / (mass_flow_kg_s * G0_M_S2)


def thrust(mass_flow_kg_s: float, effective_exhaust_velocity_m_s: float,
           pressure_thrust_n: float = 0.0) -> float:
    """Return thrust = mdot*ve + pressure-thrust contribution."""
    if mass_flow_kg_s < 0 or effective_exhaust_velocity_m_s < 0:
        raise ValueError("Mass flow and exhaust velocity must be nonnegative.")
    return mass_flow_kg_s * effective_exhaust_velocity_m_s + pressure_thrust_n


def characteristic_velocity(chamber_pressure_pa: float, throat_area_m2: float,
                            mass_flow_kg_s: float) -> float:
    """Return c* = chamber pressure * throat area / mass flow."""
    if chamber_pressure_pa <= 0 or throat_area_m2 <= 0 or mass_flow_kg_s <= 0:
        raise ValueError("Pressure, throat area, and mass flow must be positive.")
    return chamber_pressure_pa * throat_area_m2 / mass_flow_kg_s
