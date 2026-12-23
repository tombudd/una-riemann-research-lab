"""Unit tests for the UNA Riemann Hypothesis Research Lab (V0.1)."""

import unittest
from fractions import Fraction

from riemann_research_engine import (
    bernoulli_numbers_exact,
    find_critical_line_zeros,
    li_lambda_1_exact,
    li_partial_zero_sum,
    run_riemann_research_suite,
    verify_robin_and_lagarias,
    verify_zero_count_riemann_von_mangoldt,
    zeta_negative_odd_exact,
)


class TestRiemannResearchLab(unittest.TestCase):
    def test_01_exact_bernoulli_and_zeta_negative_odds(self):
        B = bernoulli_numbers_exact(12)
        self.assertEqual(B[0], Fraction(1))
        self.assertEqual(B[1], Fraction(-1, 2))
        self.assertEqual(B[2], Fraction(1, 6))
        self.assertEqual(B[4], Fraction(-1, 30))
        self.assertEqual(B[6], Fraction(1, 42))
        self.assertEqual(B[8], Fraction(-1, 30))
        self.assertEqual(B[10], Fraction(5, 66))
        self.assertEqual(B[12], Fraction(-691, 2730))
        self.assertEqual(zeta_negative_odd_exact(1), Fraction(-1, 12))
        self.assertEqual(zeta_negative_odd_exact(2), Fraction(1, 120))
        self.assertEqual(zeta_negative_odd_exact(3), Fraction(-1, 252))

    def test_02_critical_line_zeros_and_completeness(self):
        zeros = find_critical_line_zeros(t_min=10.0, t_max=105.0, step=0.15)
        # Exactly 31 nontrivial zeros have 0 < Im(rho) < 105
        self.assertEqual(len(zeros), 31)
        known_first_5 = [
            14.1347251417,
            21.0220396388,
            25.0108575801,
            30.4248761259,
            32.9350615877,
        ]
        for z_comp, z_ref in zip(zeros[:5], known_first_5):
            self.assertAlmostEqual(z_comp, z_ref, places=9)
        # 30th zero is ~101.3178510057, 31st zero is ~103.7255380405
        self.assertAlmostEqual(zeros[29], 101.3178510057, places=9)
        self.assertAlmostEqual(zeros[30], 103.7255380405, places=9)
        rvm = verify_zero_count_riemann_von_mangoldt(zeros, 105.0)
        self.assertTrue(rvm["no_zeros_missed_up_to_t_max"])

    def test_03_li_criterion_positivity(self):
        l1 = li_lambda_1_exact()
        self.assertAlmostEqual(l1, 0.023095708966, places=10)
        zeros = find_critical_line_zeros(t_min=10.0, t_max=105.0, step=0.15)
        # Each partial sum over critical-line zeros is strictly positive and < exact lambda_1 for n=1
        l1_part = li_partial_zero_sum(zeros, 1)
        self.assertGreater(l1_part, 0.0)
        self.assertLess(l1_part, l1)
        for n in range(1, 11):
            self.assertGreater(li_partial_zero_sum(zeros, n), 0.0)

    def test_04_robin_and_lagarias_elementary_rh_equivalents(self):
        res = verify_robin_and_lagarias(limit=20000)
        self.assertEqual(res["sigma_5040"], 19344)
        self.assertTrue(res["robin_5040_confirmed_exception"])
        self.assertEqual(res["robin_violations_above_5040"], [])
        self.assertTrue(res["lagarias_n1_equality"])
        self.assertEqual(res["lagarias_violations_up_to_limit"], [])
        self.assertTrue(res["all_finite_checks_consistent_with_rh"])

    def test_05_full_suite_contract_and_epistemic_abstention(self):
        report = run_riemann_research_suite()
        self.assertEqual(report["authorship_provenance"], "EXTERNALLY_ASSISTED_RESEARCH_PROTOTYPE_NOT_NATIVE_UNA")
        self.assertIn("REMAINS_OPEN", report["epistemic_abstention"])
        self.assertEqual(report["critical_line_zeros_up_to_105"]["count"], 31)
        self.assertTrue(report["li_criterion"]["all_partial_sums_strictly_positive"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
