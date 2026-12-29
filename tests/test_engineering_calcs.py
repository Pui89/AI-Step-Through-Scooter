import unittest
from pui89_engineering_calcs import ideal_braking_distance_m, wheel_torque_nm, grade_force_n, assist_energy_wh
class TestScooterCalculators(unittest.TestCase):
    def test_braking(self): self.assertAlmostEqual(ideal_braking_distance_m(10,5),10)
    def test_torque(self): self.assertGreater(wheel_torque_nm(180,0.25,500),0)
    def test_grade_force(self): self.assertGreater(grade_force_n(180,10),0)
    def test_assist_energy(self): self.assertAlmostEqual(assist_energy_wh(1000,0.8,0.9),720)
    def test_fraction_bounds(self):
        with self.assertRaises(ValueError): assist_energy_wh(1000,1.2)
if __name__ == "__main__": unittest.main()
