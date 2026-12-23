"""Unit tests for Keiper-Li Cauchy coefficients (lambda_1..20) & Turing T=500 verification."""

import unittest

from riemann_keiper_li_and_turing import (
    c_log_gamma,
    compute_keiper_li_coefficients,
    log_two_xi,
    run_keiper_li_and_turing_suite,
)
from riemann_research_engine import li_lambda_1_exact


class TestKeiperLiAndTuring(unittest.TestCase):
    def test_01_lanczos_and_xi_functional_equation(self):
        # Gamma(1) = 1 => log Gamma(1) = 0; Gamma(5) = 24 => log(24)
        self.assertAlmostEqual(c_log_gamma(1.0 + 0j).real, 0.0, places=13)
        import math
        self.assertAlmostEqual(c_log_gamma(5.0 + 0j).real, math.log(24.0), places=13)
        # Functional equation: xi(s) == xi(1 - s)
        s = 0.73 + 2.15j
        self.assertAlmostEqual(log_two_xi(s).real, log_two_xi(1.0 - s).real, places=10)
        self.assertAlmostEqual(log_two_xi(s).imag, log_two_xi(1.0 - s).imag, places=10)

    def test_02_keiper_li_lambda_1_to_20_exact_and_positive(self):
        lambdas = compute_keiper_li_coefficients(max_n=20, radius=0.65, samples=128)
        self.assertEqual(len(lambdas), 20)
        # Known literature values (Keiper 1992 / Bombieri-Lagarias 1999)
        self.assertAlmostEqual(lambdas[0], li_lambda_1_exact(), places=11)
        self.assertAlmostEqual(lambdas[0], 0.023095708966, places=10)
        self.assertAlmostEqual(lambdas[1], 0.092345735228, places=9)
        self.assertAlmostEqual(lambdas[2], 0.207638920554, places=9)
        self.assertAlmostEqual(lambdas[3], 0.368790479492, places=8)
        self.assertTrue(all(v > 0.0 for v in lambdas))
        # Monotonically increasing for n = 1..20
        for i in range(19):
            self.assertLess(lambdas[i], lambdas[i + 1])

    def test_03_turing_zone_up_to_500_completeness(self):
        report = run_keiper_li_and_turing_suite()
        tz = report["turing_zone_up_to_500"]
        # Exactly 269 nontrivial zeros have 0 < Im(rho) < 500 (M(500) = 269.586731)
        self.assertEqual(tz["zeros_found"], 269)
        self.assertAlmostEqual(tz["first_zero"], 14.134725142, places=8)
        self.assertTrue(tz["riemann_von_mangoldt"]["no_zeros_missed_up_to_t_max"])
        self.assertTrue(report["keiper_li_cauchy_coefficients_1_to_20"]["all_20_strictly_positive"])

    def test_04_adversarial_seam_continuity_and_fail_closed_guards(self):
        from riemann_research_engine import hardy_z, zeta_euler_maclaurin
        # Continuity across the t = 150.0 Euler-Maclaurin / Riemann-Siegel transition seam
        z_left = hardy_z(149.9999)
        z_right = hardy_z(150.0001)
        self.assertLess(abs(z_left - z_right), 1e-3)
        # Fail-closed guards on invalid inputs
        with self.assertRaises(ValueError):
            hardy_z(2.0)
        with self.assertRaises(ValueError):
            zeta_euler_maclaurin(1.0 + 0.0j)
        with self.assertRaises(ValueError):
            compute_keiper_li_coefficients(max_n=0)
        with self.assertRaises(ValueError):
            compute_keiper_li_coefficients(max_n=5, radius=0.95)
        # Reflection formula check for Re(z) < 0.5: Gamma(0.25) * Gamma(0.75) = pi * sqrt(2)
        import math
        lhs = c_log_gamma(0.25 + 0j).real + c_log_gamma(0.75 + 0j).real
        self.assertAlmostEqual(lhs, math.log(math.pi * math.sqrt(2.0)), places=13)


if __name__ == "__main__":
    unittest.main(verbosity=2)
