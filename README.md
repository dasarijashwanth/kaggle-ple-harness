# kaggle-ple-harness

A formula harness for Kaggle's [Physical Engineering's Last Exam (PLE)](https://www.kaggle.com/competitions/physical-engineerings-last-exam), covering **structural**, **electrical**, and **thermal** engineering.

[![Tests](https://github.com/dasarijashwanth/kaggle-ple-harness/actions/workflows/tests.yml/badge.svg)](https://github.com/dasarijashwanth/kaggle-ple-harness/actions/workflows/tests.yml)

## Results

- **Tests: 26/26 passing**
- **Worked benchmark: 12/12 passing** (four cases per domain)
- Dependencies: none — Python 3.10+ standard library only
- Units: SI throughout; radiation and Carnot temperatures are absolute (kelvin)

## Why a harness?

Exam-style engineering problems fail in predictable places: a dropped factor of 3 in a deflection, a radius used where a diameter belongs, Celsius fed into a fourth-power radiation law, or a parallel resistance added as if it were in series. This repository turns each recurring formula into a named, unit-explicit Python function with input validation, then pins its behavior with tests whose expected values are worked independently of the implementation.

Every function name states the quantity, every parameter name states its unit (for example `second_moment_m4`, `capacitance_f`, `temperature_difference_k`), and impossible inputs — zero area, an empty resistor list, emissivity above 1, a cold reservoir hotter than the hot reservoir — raise `ValueError` instead of silently returning a plausible-looking number.

## Formulas

### Structural mechanics

| Quantity | Formula | Function |
| --- | --- | --- |
| Axial stress | $\sigma = P/A$ | `axial_stress` |
| Hooke's law | $\sigma = E\varepsilon$ | `hooke_stress` |
| Bending stress | $\sigma = My/I$ | `bending_stress` |
| Cantilever tip deflection | $\delta = PL^3/(3EI)$ | `cantilever_tip_deflection` |
| Euler buckling load | $P_{cr} = \pi^2 EI/(KL)^2$ | `euler_buckling_load` |
| Torsional shear stress | $\tau = Tr/J$ | `torsional_shear_stress` |
| Transverse shear stress | $\tau = VQ/(It)$ | `transverse_shear_stress` |
| Factor of safety | $FS = \text{capacity}/\text{demand}$ | `factor_of_safety` |

### Electrical engineering

| Quantity | Formula | Function |
| --- | --- | --- |
| Ohm's law | $V = IR$ | `ohms_law_voltage` |
| DC power | $P = VI$ | `electrical_power` |
| Series resistance | $R_{eq} = R_1 + R_2 + \cdots$ | `series_resistance` |
| Parallel resistance | $R_{eq} = 1/(1/R_1 + 1/R_2 + \cdots)$ | `parallel_resistance` |
| Capacitive reactance | $X_C = 1/(2\pi f C)$ | `capacitive_reactance` |
| Inductive reactance | $X_L = 2\pi f L$ | `inductive_reactance` |
| LC resonant frequency | $f_0 = 1/(2\pi\sqrt{LC})$ | `resonant_frequency` |
| RC time constant | $\tau = RC$ | `rc_time_constant` |

### Thermal engineering

| Quantity | Formula | Function |
| --- | --- | --- |
| Fourier conduction | $q = kA\Delta T/L$ | `conduction_heat_rate` |
| Newton convection | $q = hA\Delta T$ | `convection_heat_rate` |
| Net radiation | $q = \varepsilon\sigma A(T_s^4 - T_{sur}^4)$ | `radiation_heat_rate` |
| Thermal expansion | $\Delta L = \alpha L\Delta T$ | `thermal_expansion` |
| Sensible heat | $Q = mc\Delta T$ | `sensible_heat` |
| Plane-wall thermal resistance | $R = L/(kA)$ | `thermal_resistance` |
| Heat flux | $q'' = q/A$ | `heat_flux` |
| Carnot efficiency | $\eta = 1 - T_c/T_h$ | `carnot_efficiency` |

## Usage

```python
import ple_harness as ple

# Structural: bending stress for M = 1000 N m, y = 0.05 m, I = 1e-5 m^4
print(ple.bending_stress(1000, 0.05, 0.00001))        # 5000000.0 Pa

# Electrical: two 10 ohm resistors in parallel
print(ple.parallel_resistance([10, 10]))               # 5.0 ohm

# Thermal: conduction through a 0.05 m wall
print(ple.conduction_heat_rate(50, 0.1, 100, 0.05))    # 10000.0 W
```

## Run the benchmark and tests

```bash
python ple_harness.py
# PASS  structural axial stress: 100000.0 (expected 100000)
# ...
# Benchmark: 12/12 passed

PYTHONPATH=. python -m unittest discover -s tests -v
# Ran 26 tests in ...
# OK
```

The 26 tests are organized as 8 structural + 8 electrical + 8 thermal + 1 input-validation test + 1 test asserting the benchmark is 12/12. GitHub Actions runs both the benchmark and the full suite on every push and pull request.

## Repository layout

```text
ple_harness.py               # 24 formula functions + 12-case benchmark
tests/test_ple_harness.py    # 26 unit tests
.github/workflows/tests.yml  # CI: benchmark + tests
WRITEUP.md                   # Kaggle writeup draft
```

## Assumptions and limits

- Structural formulas assume linear-elastic material behavior, small deflections, and prismatic members; Euler buckling applies to slender columns where elastic buckling precedes yielding.
- Electrical formulas assume ideal lumped components; reactance and resonance use sinusoidal steady state.
- Thermal formulas assume steady state and constant properties; radiation uses absolute temperature and a single emissivity, and Carnot efficiency is an upper bound, not a prediction for a real engine.
- Inputs must be finite and positive (emissivity may be zero and must not exceed 1), matching the physical quantities these formulas describe.

## Kaggle writeup

A draft writeup based on this README is in [`WRITEUP.md`](WRITEUP.md).
