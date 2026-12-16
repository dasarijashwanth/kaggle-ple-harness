"""Twenty-six tests for the PLE formula harness.

Layout: 8 structural + 8 electrical + 8 thermal + 1 validation +
1 twelve-case benchmark test = 26 tests.
"""

import math
import unittest

import ple_harness as ple


class StructuralTests(unittest.TestCase):
    def test_01_axial_stress(self):
        self.assertAlmostEqual(ple.axial_stress(1000, 0.01), 100_000)

    def test_02_hooke_stress(self):
        self.assertAlmostEqual(ple.hooke_stress(200e9, 0.001), 200_000_000)

    def test_03_bending_stress(self):
        self.assertAlmostEqual(ple.bending_stress(1000, 0.05, 0.00001), 5_000_000)

    def test_04_cantilever_tip_deflection(self):
        actual = ple.cantilever_tip_deflection(100, 2, 200e9, 0.00001)
        self.assertAlmostEqual(actual, 1 / 7500)

    def test_05_euler_buckling_load(self):
        actual = ple.euler_buckling_load(200e9, 0.00001, 1, 2)
        self.assertAlmostEqual(actual, math.pi**2 * 500_000)

    def test_06_torsional_shear_stress(self):
        self.assertAlmostEqual(ple.torsional_shear_stress(100, 0.02, 0.00002), 100_000)

    def test_07_transverse_shear_stress(self):
        actual = ple.transverse_shear_stress(1000, 0.001, 0.0001, 0.01)
        self.assertAlmostEqual(actual, 1_000_000)

    def test_08_factor_of_safety(self):
        self.assertAlmostEqual(ple.factor_of_safety(250, 100), 2.5)


class ElectricalTests(unittest.TestCase):
    def test_09_ohms_law_voltage(self):
        self.assertAlmostEqual(ple.ohms_law_voltage(2, 12), 24)

    def test_10_electrical_power(self):
        self.assertAlmostEqual(ple.electrical_power(24, 2), 48)

    def test_11_series_resistance(self):
        self.assertAlmostEqual(ple.series_resistance([10, 20, 30]), 60)

    def test_12_parallel_resistance(self):
        self.assertAlmostEqual(ple.parallel_resistance([6, 3]), 2)

    def test_13_capacitive_reactance(self):
        actual = ple.capacitive_reactance(50, 0.0001)
        self.assertAlmostEqual(actual, 1 / (2 * math.pi * 50 * 0.0001))

    def test_14_inductive_reactance(self):
        self.assertAlmostEqual(ple.inductive_reactance(50, 0.1), 10 * math.pi)

    def test_15_resonant_frequency(self):
        actual = ple.resonant_frequency(0.01, 0.0001)
        self.assertAlmostEqual(actual, 1000 / (2 * math.pi))

    def test_16_rc_time_constant(self):
        self.assertAlmostEqual(ple.rc_time_constant(1000, 0.001), 1)


class ThermalTests(unittest.TestCase):
    def test_17_conduction_heat_rate(self):
        self.assertAlmostEqual(ple.conduction_heat_rate(50, 0.1, 100, 0.05), 10_000)

    def test_18_convection_heat_rate(self):
        self.assertAlmostEqual(ple.convection_heat_rate(10, 2, 30), 600)

    def test_19_radiation_heat_rate(self):
        actual = ple.radiation_heat_rate(0.9, 2, 400, 300)
        expected = 0.9 * ple.STEFAN_BOLTZMANN * 2 * (400**4 - 300**4)
        self.assertAlmostEqual(actual, expected)

    def test_20_thermal_expansion(self):
        self.assertAlmostEqual(ple.thermal_expansion(12e-6, 10, 50), 0.006)

    def test_21_sensible_heat(self):
        self.assertAlmostEqual(ple.sensible_heat(2, 4186, 10), 83_720)

    def test_22_thermal_resistance(self):
        self.assertAlmostEqual(ple.thermal_resistance(0.05, 50, 0.1), 0.01)

    def test_23_heat_flux(self):
        self.assertAlmostEqual(ple.heat_flux(10_000, 0.1), 100_000)

    def test_24_carnot_efficiency(self):
        self.assertAlmostEqual(ple.carnot_efficiency(300, 600), 0.5)


class HarnessTests(unittest.TestCase):
    def test_25_validation_rejects_impossible_inputs(self):
        with self.assertRaises(ValueError):
            ple.axial_stress(1000, 0)
        with self.assertRaises(ValueError):
            ple.parallel_resistance([])
        with self.assertRaises(ValueError):
            ple.radiation_heat_rate(1.5, 1, 400, 300)
        with self.assertRaises(ValueError):
            ple.carnot_efficiency(600, 300)

    def test_26_benchmark_is_twelve_of_twelve(self):
        results = ple.run_benchmark()
        self.assertEqual(len(results), 12)
        self.assertEqual(sum(bool(result["passed"]) for result in results), 12)


if __name__ == "__main__":
    unittest.main()
