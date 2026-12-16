"""Formula harness for Kaggle's Physical Engineering's Last Exam (PLE).

A small, dependency-free collection of structural, electrical, and thermal
engineering formulas. All inputs and outputs use SI units unless a function
docstring says otherwise. Temperatures in radiation and Carnot formulas are
absolute temperatures in kelvin.

The formulas are intentionally explicit: each function names the physical
quantities it consumes so a worked exam-style calculation can be audited
line by line instead of hidden inside a spreadsheet cell.
"""

from __future__ import annotations

import math
from collections.abc import Iterable

STEFAN_BOLTZMANN = 5.670374419e-8  # W m^-2 K^-4


def _positive(name: str, value: float) -> float:
    value = float(value)
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name} must be a finite positive number")
    return value


def _nonnegative(name: str, value: float) -> float:
    value = float(value)
    if not math.isfinite(value) or value < 0:
        raise ValueError(f"{name} must be a finite nonnegative number")
    return value


def _resistors(values: Iterable[float]) -> list[float]:
    resistors = [_positive("resistance", value) for value in values]
    if not resistors:
        raise ValueError("at least one resistance is required")
    return resistors


# ---------------------------------------------------------------------------
# Structural mechanics
# ---------------------------------------------------------------------------

def axial_stress(force_n: float, area_m2: float) -> float:
    """Return axial stress sigma = P / A, in pascals."""
    return _positive("force_n", force_n) / _positive("area_m2", area_m2)


def hooke_stress(youngs_modulus_pa: float, strain: float) -> float:
    """Return linear-elastic stress sigma = E * epsilon, in pascals."""
    return _positive("youngs_modulus_pa", youngs_modulus_pa) * _positive("strain", strain)


def bending_stress(moment_nm: float, distance_from_neutral_axis_m: float, second_moment_m4: float) -> float:
    """Return bending stress sigma = M*y / I, in pascals."""
    moment = _positive("moment_nm", moment_nm)
    distance = _positive("distance_from_neutral_axis_m", distance_from_neutral_axis_m)
    second_moment = _positive("second_moment_m4", second_moment_m4)
    return moment * distance / second_moment


def cantilever_tip_deflection(load_n: float, length_m: float, youngs_modulus_pa: float, second_moment_m4: float) -> float:
    """Return end-loaded cantilever deflection delta = P*L^3 / (3*E*I), in metres."""
    load = _positive("load_n", load_n)
    length = _positive("length_m", length_m)
    modulus = _positive("youngs_modulus_pa", youngs_modulus_pa)
    second_moment = _positive("second_moment_m4", second_moment_m4)
    return load * length**3 / (3 * modulus * second_moment)


def euler_buckling_load(youngs_modulus_pa: float, second_moment_m4: float, effective_length_factor: float, length_m: float) -> float:
    """Return Euler critical load P_cr = pi^2*E*I / (K*L)^2, in newtons."""
    modulus = _positive("youngs_modulus_pa", youngs_modulus_pa)
    second_moment = _positive("second_moment_m4", second_moment_m4)
    factor = _positive("effective_length_factor", effective_length_factor)
    length = _positive("length_m", length_m)
    return math.pi**2 * modulus * second_moment / (factor * length) ** 2


def torsional_shear_stress(torque_nm: float, radius_m: float, polar_second_moment_m4: float) -> float:
    """Return torsional shear stress tau = T*r / J, in pascals."""
    torque = _positive("torque_nm", torque_nm)
    radius = _positive("radius_m", radius_m)
    polar = _positive("polar_second_moment_m4", polar_second_moment_m4)
    return torque * radius / polar


def transverse_shear_stress(shear_force_n: float, first_moment_m3: float, second_moment_m4: float, thickness_m: float) -> float:
    """Return horizontal shear stress tau = V*Q / (I*t), in pascals."""
    shear = _positive("shear_force_n", shear_force_n)
    first_moment = _positive("first_moment_m3", first_moment_m3)
    second_moment = _positive("second_moment_m4", second_moment_m4)
    thickness = _positive("thickness_m", thickness_m)
    return shear * first_moment / (second_moment * thickness)


def factor_of_safety(capacity: float, demand: float) -> float:
    """Return dimensionless factor of safety = capacity / demand."""
    return _positive("capacity", capacity) / _positive("demand", demand)


# ---------------------------------------------------------------------------
# Electrical engineering
# ---------------------------------------------------------------------------

def ohms_law_voltage(current_a: float, resistance_ohm: float) -> float:
    """Return voltage V = I*R, in volts."""
    return _positive("current_a", current_a) * _positive("resistance_ohm", resistance_ohm)


def electrical_power(voltage_v: float, current_a: float) -> float:
    """Return DC electrical power P = V*I, in watts."""
    return _positive("voltage_v", voltage_v) * _positive("current_a", current_a)


def series_resistance(resistances_ohm: Iterable[float]) -> float:
    """Return R_eq = R1 + R2 + ... for resistors in series, in ohms."""
    return sum(_resistors(resistances_ohm))


def parallel_resistance(resistances_ohm: Iterable[float]) -> float:
    """Return R_eq = 1 / (1/R1 + 1/R2 + ...) in ohms."""
    return 1 / sum(1 / resistance for resistance in _resistors(resistances_ohm))


def capacitive_reactance(frequency_hz: float, capacitance_f: float) -> float:
    """Return X_C = 1 / (2*pi*f*C), in ohms."""
    frequency = _positive("frequency_hz", frequency_hz)
    capacitance = _positive("capacitance_f", capacitance_f)
    return 1 / (2 * math.pi * frequency * capacitance)


def inductive_reactance(frequency_hz: float, inductance_h: float) -> float:
    """Return X_L = 2*pi*f*L, in ohms."""
    frequency = _positive("frequency_hz", frequency_hz)
    inductance = _positive("inductance_h", inductance_h)
    return 2 * math.pi * frequency * inductance


def resonant_frequency(inductance_h: float, capacitance_f: float) -> float:
    """"Return ideal LC resonant frequency f0 = 1 / (2*pi*sqrt(L*C)), in hertz."""
    inductance = _positive("inductance_h", inductance_h)
    capacitance = _positive("capacitance_f", capacitance_f)
    return 1 / (2 * math.pi * math.sqrt(inductance * capacitance))


def rc_time_constant(resistance_ohm: float, capacitance_f: float) -> float:
    """Return RC time constant tau = R*C, in seconds."""
    return _positive("resistance_ohm", resistance_ohm) * _positive("capacitance_f", capacitance_f)


# ---------------------------------------------------------------------------
# Thermal engineering
# ---------------------------------------------------------------------------

def conduction_heat_rate(thermal_conductivity_w_mk: float, area_m2: float, temperature_difference_k: float, thickness_m: float) -> float:
    """Return Fourier conduction rate q = k*A*delta_T / L, in watts."""
    conductivity = _positive("thermal_conductivity_w_mk", thermal_conductivity_w_mk)
    area = _positive("area_m2", area_m2)
    delta_t = _positive("temperature_difference_k", temperature_difference_k)
    thickness = _positive("thickness_m", thickness_m)
    return conductivity * area * delta_t / thickness


def convection_heat_rate(heat_transfer_coefficient_w_m2k: float, area_m2: float, temperature_difference_k: float) -> float:
    """Return Newton cooling rate q = h*A*delta_T, in watts."""
    coefficient = _positive("heat_transfer_coefficient_w_m2k", heat_transfer_coefficient_w_m2k)
    area = _positive("area_m2", area_m2)
    delta_t = _positive("temperature_difference_k", temperature_difference_k)
    return coefficient * area * delta_t


def radiation_heat_rate(emissivity: float, area_m2: float, surface_temperature_k: float, surroundings_temperature_k: float) -> float:
    """Return net radiation q = epsilon*sigma*A*(T_s^4 - T_sur^4), in watts."""
    emissivity = _nonnegative("emissivity", emissivity)
    if emissivity > 1:
        raise ValueError("emissivity must not exceed 1")
    area = _positive("area_m2", area_m2)
    surface = _positive("surface_temperature_k", surface_temperature_k)
    surroundings = _positive("surroundings_temperature_k", surroundings_temperature_k)
    return emissivity * STEFAN_BOLTZMANN * area * (surface**4 - surroundings**4)


def thermal_expansion(coefficient_per_k: float, length_m: float, temperature_difference_k: float) -> float:
    """Return linear thermal expansion delta_L = alpha*L*delta_T, in metres."""
    coefficient = _positive("coefficient_per_k", coefficient_per_k)
    length = _positive("length_m", length_m)
    delta_t = _positive("temperature_difference_k", temperature_difference_k)
    return coefficient * length * delta_t


def sensible_heat(mass_kg: float, specific_heat_j_kgk: float, temperature_difference_k: float) -> float:
    """Return sensible heat Q = m*c*delta_T, in joules."""
    mass = _positive("mass_kg", mass_kg)
    specific_heat = _positive("specific_heat_j_kgk", specific_heat_j_kgk)
    delta_t = _positive("temperature_difference_k", temperature_difference_k)
    return mass * specific_heat * delta_t


def thermal_resistance(thickness_m: float, thermal_conductivity_w_mk: float, area_m2: float) -> float:
    """Return plane-wall thermal resistance R = L / (k*A), in K/W."""
    thickness = _positive("thickness_m", thickness_m)
    conductivity = _positive("thermal_conductivity_w_mk", thermal_conductivity_w_mk)
    area = _positive("area_m2", area_m2)
    return thickness / (conductivity * area)


def heat_flux(heat_rate_w: float, area_m2: float) -> float:
    """Return heat flux q'' = q / A, in W/m^2."""
    return _positive("heat_rate_w", heat_rate_w) / _positive("area_m2", area_m2)


def carnot_efficiency(cold_temperature_k: float, hot_temperature_k: float) -> float:
    """Return Carnot efficiency eta = 1 - T_c/T_h (absolute temperatures)."""
    cold = _positive("cold_temperature_k", cold_temperature_k)
    hot = _positive("hot_temperature_k", hot_temperature_k)
    if cold >= hot:
        raise ValueError("cold_temperature_k must be below hot_temperature_k")
    return 1 - cold / hot


# ---------------------------------------------------------------------------
# Twelve-case worked benchmark (four cases per domain)
# ---------------------------------------------------------------------------

def benchmark_cases() -> list[tuple[str, float, float]]:
    """Return (name, computed value, independently expected value) triples."""
    return [
        ("structural axial stress", axial_stress(1000, 0.01), 100_000),
        ("structural bending stress", bending_stress(1000, 0.05, 0.00001), 5_000_000),
        ("structural torsional shear", torsional_shear_stress(100, 0.02, 0.00002), 100_000),
        ("structural factor of safety", factor_of_safety(250, 100), 2.5),
        ("electrical Ohm's law", ohms_law_voltage(2, 12), 24),
        ("electrical power", electrical_power(24, 2), 48),
        ("electrical series resistance", series_resistance([10, 20, 30]), 60),
        ("electrical parallel resistance", parallel_resistance([10, 10]), 5),
        ("thermal conduction", conduction_heat_rate(50, 0.1, 100, 0.05), 10_000),
        ("thermal convection", convection_heat_rate(10, 2, 30), 600),
        ("thermal expansion", thermal_expansion(12e-6, 10, 50), 0.006),
        ("thermal Carnot efficiency", carnot_efficiency(300, 600), 0.5),
    ]


def run_benchmark() -> list[dict[str, object]]:
    """Evaluate the 12 benchmark cases and return one result dict per case."""
    results = []
    for name, actual, expected in benchmark_cases():
        results.append({
            "name": name,
            "actual": actual,
            "expected": expected,
            "passed": math.isclose(actual, expected, rel_tol=1e-9, abs_tol=1e-12),
        })
    return results


if __name__ == "__main__":
    benchmark = run_benchmark()
    for result in benchmark:
        status = "PASS" if result["passed"] else "FAIL"
        print(f"{status}  {result['name']}: {result['actual']} (expected {result['expected']})")
    passed = sum(bool(result["passed"]) for result in benchmark)
    print(f"Benchmark: {passed}/{len(benchmark)} passed")
    raise SystemExit(0 if passed == len(benchmark) else 1)
