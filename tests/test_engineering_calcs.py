import math
import unittest

from pui89_engineering_calcs import (
    assist_energy_wh,
    grade_force_n,
    hydrostatic_pressure_kpa,
    ideal_braking_distance_m,
    reaction_distance_m,
    wheel_speed_rpm,
    wheel_torque_nm,
)


class TestScooterCalculators(unittest.TestCase):
    def test_braking(self):
        self.assertAlmostEqual(ideal_braking_distance_m(10, 5), 10)

    def test_torque_is_per_driven_wheel(self):
        self.assertAlmostEqual(wheel_torque_nm(0.25, 500, 1), 500 * 0.25 / 0.85)
        self.assertAlmostEqual(wheel_torque_nm(0.25, 500, 2), 500 * 0.25 / (2 * 0.85))

    def test_grade_force_uphill(self):
        self.assertGreater(grade_force_n(180, 10), 0)

    def test_grade_force_downhill_signed(self):
        self.assertLess(grade_force_n(180, -10, 0.005), 0)

    def test_assist_energy(self):
        self.assertAlmostEqual(assist_energy_wh(1000, 0.8, 0.9), 720)

    def test_fraction_bounds(self):
        for args in ((1000, 1.2, 0.9), (1000, 0.8, 1.2), (1000, -0.1, 0.9)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                assist_energy_wh(*args)

    def test_wading_static_pressure_at_200mm(self):
        self.assertAlmostEqual(hydrostatic_pressure_kpa(0.2), 998 * 9.80665 * 0.2 / 1000)

    def test_wheel_speed(self):
        self.assertAlmostEqual(wheel_speed_rpm(1.0, 0.25), 1.0 / (2 * math.pi * 0.25) * 60)

    def test_reaction_distance(self):
        self.assertAlmostEqual(reaction_distance_m(10, 0.3), 3)

    def test_invalid_numeric_inputs(self):
        for value in (True, float("nan"), float("inf"), "180"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                grade_force_n(value, 10)

    def test_invalid_grade_inputs(self):
        for value in (True, float("nan"), float("inf"), "10"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                grade_force_n(180, value)

    def test_driven_wheels_must_be_positive_integer(self):
        for value in (0, -1, 2.5, True, "2"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                wheel_torque_nm(0.25, 500, value)

    def test_efficiency_and_deceleration_validation(self):
        with self.assertRaises(ValueError):
            wheel_torque_nm(0.25, 500, efficiency=1.1)
        with self.assertRaises(ValueError):
            ideal_braking_distance_m(10, 0)


if __name__ == "__main__":
    unittest.main()
