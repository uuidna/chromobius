import unittest
from chromobius_qpu.mcp_client import call_tool
from chromobius_qpu import quantumlib_metadata, repetition_code, steane_correction, willow_processor


class ChromobiusAdapterTests(unittest.TestCase):
    def test_quantumlib_and_decoders(self) -> None:
        repo = quantumlib_metadata()["structuredContent"]["repositories"][0]
        self.assertEqual(repo["name"], "chromobius")
        self.assertTrue(repo["sealed"])
        steane = steane_correction()["structuredContent"]
        self.assertEqual(steane["corrected"], 14)
        self.assertTrue(steane["correctsAnySingle"])
        willow = willow_processor()["structuredContent"]
        self.assertEqual(willow["qubits"], 105)
        self.assertTrue(willow["belowThreshold"])
        qec = repetition_code(0.1)["structuredContent"]
        self.assertLess(qec["at"]["logicalError"], 0.1)


    def test_full_use_cases(self) -> None:
        from chromobius_qpu.mcp_client import assert_proof_receipt
        assert_proof_receipt(call_tool("algorithm", {"name": "steane"}))
        with self.assertRaises(RuntimeError):
            repetition_code(-0.5)


if __name__ == "__main__":
    unittest.main()
