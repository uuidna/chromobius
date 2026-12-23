import math
import unittest

from chromobius_qpu import quantumlib_metadata, repetition_code, steane_correction


def exact_bit_flip(p: float) -> float:
    return 3 * p**2 - 2 * p**3


class ChromobiusAdapterTests(unittest.TestCase):
    def test_metadata_names_upstream_package(self) -> None:
        meta = quantumlib_metadata()
        self.assertEqual(meta["repository"], "chromobius")
        self.assertEqual(meta["package"], "chromobius")
        self.assertEqual(sorted(meta["functions"]), ["repetition_code", "steane_correction"])

    def test_steane_corrects_every_single_x_and_z_error(self) -> None:
        steane = steane_correction()
        self.assertEqual(steane["total"], 14)
        self.assertEqual(steane["corrected"], 14)
        self.assertTrue(steane["correctsAnySingle"])

    def test_repetition_code_matches_exact_rate_within_five_sigma(self) -> None:
        for p in (0.01, 0.05, 0.1, 0.3):
            r = repetition_code(p, shots=200_000, seed=7)
            exact = exact_bit_flip(p)
            sigma = math.sqrt(exact * (1 - exact) / r["shots"])
            self.assertLess(abs(r["logicalError"] - exact), 5 * sigma, (p, r["logicalError"], exact))

    def test_repetition_code_below_physical_rate_at_p_point_one(self) -> None:
        r = repetition_code(0.1)
        self.assertEqual(r["physicalError"], 0.1)
        self.assertLess(r["logicalError"], 0.1)

    def test_repetition_code_is_seeded(self) -> None:
        self.assertEqual(repetition_code(0.1, shots=10_000, seed=3), repetition_code(0.1, shots=10_000, seed=3))

    def test_rejects_bad_input(self) -> None:
        with self.assertRaises(ValueError):
            repetition_code(-0.5)
        with self.assertRaises(ValueError):
            repetition_code(1.5)
        with self.assertRaises(ValueError):
            repetition_code(0.1, shots=0)

    def test_no_network_client_remains(self) -> None:
        import importlib.util

        import chromobius_qpu

        self.assertIsNone(importlib.util.find_spec("chromobius_qpu.mcp_client"))
        self.assertFalse(hasattr(chromobius_qpu, "willow_processor"))


if __name__ == "__main__":
    unittest.main()
