"""G1 regression checks for unknown-road-surface handling."""
import unittest

from pui89_motorcycle.risk_baseline import classify_scenario


class ScooterG1UnknownSurfaceTests(unittest.TestCase):
    def test_unknown_surface_never_reports_normal(self):
        result = classify_scenario({
            "surface": "unknown",
            "traction_estimate": 0.9,
            "visibility_m": 100.0,
            "obstacle_distance_m": 50.0,
            "observation_age_ms": 100,
        })
        self.assertEqual(result["state"], "UNKNOWN_DEGRADED")
        self.assertIn("surface", result["evidence_flags"])
        self.assertEqual(result["authority"], "ADVISORY_ONLY_NO_ACTUATION")

    def test_unknown_surface_still_degrades_when_other_signals_look_nominal(self):
        result = classify_scenario({
            "surface": "unknown",
            "traction_estimate": 1.0,
            "visibility_m": 200.0,
            "obstacle_distance_m": 100.0,
            "observation_age_ms": 0,
        })
        self.assertNotEqual(result["state"], "NORMAL")


if __name__ == "__main__":
    unittest.main()
