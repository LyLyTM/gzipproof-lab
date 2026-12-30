import unittest
from fractions import Fraction

from gzipproof_lab import (
    amdahl_ceilings,
    calendar_share,
    leverage,
    naive_lines_per_architecture,
    throughput,
    time_shares,
    wait_over_generating,
    waiting_sensitivity,
)


class TestTimeShares(unittest.TestCase):
    def test_rest_is_14_hours(self):
        self.assertEqual(time_shares()["rest_hours"], 14)

    def test_shares_sum_to_one(self):
        s = time_shares()
        self.assertEqual(s["generating"] + s["waiting"] + s["rest"], 1)

    def test_exact_shares(self):
        s = time_shares()
        self.assertEqual(s["generating"], Fraction(35, 171))
        self.assertEqual(s["waiting"], Fraction(122, 171))
        self.assertEqual(s["rest"], Fraction(14, 171))

    def test_wait_dominates_generating(self):
        self.assertEqual(wait_over_generating(), Fraction(122, 35))
        self.assertGreater(wait_over_generating(), Fraction(7, 2) - Fraction(1, 50))


class TestAmdahl(unittest.TestCase):
    def test_eliminate_generating_ceiling(self):
        self.assertEqual(amdahl_ceilings()["eliminate_generating"],
                         Fraction(171, 136))

    def test_eliminate_waiting_ceiling(self):
        self.assertEqual(amdahl_ceilings()["eliminate_waiting"],
                         Fraction(171, 49))

    def test_halving_wait_beats_halving_generation(self):
        a = amdahl_ceilings()
        self.assertEqual(a["halve_waiting_saves"], Fraction(61, 171))
        self.assertEqual(a["halve_generating_saves"], Fraction(35, 342))
        self.assertGreater(a["halve_waiting_saves"],
                           3 * a["halve_generating_saves"])


class TestLeverage(unittest.TestCase):
    def test_lines_per_message(self):
        self.assertEqual(leverage()["lines_per_message"],
                         Fraction(18111, 104))

    def test_message_rates(self):
        lev = leverage()
        self.assertEqual(lev["messages_per_week"], Fraction(208, 3))
        self.assertEqual(lev["messages_per_day"], Fraction(208, 21))

    def test_agent_minutes_per_message(self):
        self.assertEqual(leverage()["agent_minutes_per_message"],
                         Fraction(171 * 60, 416))


class TestThroughput(unittest.TestCase):
    def test_lines_per_week_exact(self):
        self.assertEqual(throughput()["lines_per_week"], 12_074)

    def test_lines_per_agent_hour(self):
        self.assertEqual(throughput()["lines_per_agent_hour"],
                         Fraction(24148, 57))

    def test_calendar_share(self):
        self.assertEqual(calendar_share(), Fraction(19, 112))

    def test_naive_per_architecture_not_integer(self):
        self.assertEqual(naive_lines_per_architecture(),
                         Fraction(72444, 5))
        self.assertNotEqual(naive_lines_per_architecture().denominator, 1)


class TestSensitivity(unittest.TestCase):
    def test_about_122_rounding_band(self):
        _, rest_low = waiting_sensitivity(Fraction(1, 2))
        _, rest_high = waiting_sensitivity(Fraction(-1, 2))
        self.assertEqual(rest_low, Fraction(27, 2))
        self.assertEqual(rest_high, Fraction(29, 2))


if __name__ == "__main__":
    unittest.main()
