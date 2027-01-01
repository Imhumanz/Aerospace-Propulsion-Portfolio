import math
import pytest

from propulsion.ideal_nozzle import area_mach, pressure_ratio, ideal_exit_velocity
from propulsion.performance import specific_impulse, thrust, characteristic_velocity


def test_area_mach_at_sonic_condition_is_one():
    assert area_mach(1.0, 1.4) == pytest.approx(1.0)


def test_pressure_ratio_at_zero_mach_is_one():
    assert pressure_ratio(0.0, 1.4) == pytest.approx(1.0)


def test_ideal_exit_velocity_is_positive():
    assert ideal_exit_velocity(3000.0, 2.0, 1.2, 355.0) > 0


def test_specific_impulse():
    assert specific_impulse(9806.65, 1.0) == pytest.approx(1000.0)


def test_thrust_includes_pressure_term():
    assert thrust(2.0, 1000.0, 50.0) == pytest.approx(2050.0)


def test_characteristic_velocity():
    assert characteristic_velocity(2.0e6, 0.01, 1.0) == pytest.approx(20000.0)


def test_invalid_gamma_rejected():
    with pytest.raises(ValueError):
        area_mach(1.0, 1.0)
