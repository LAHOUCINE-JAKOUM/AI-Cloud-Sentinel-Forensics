import importlib.util
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEPENDENCIES_AVAILABLE = all(
    importlib.util.find_spec(name) is not None
    for name in ("numpy", "pandas", "sklearn")
)


class SourceValidationTests(unittest.TestCase):
    def test_source_compiles_without_importing_optional_dependencies(self):
        source = (ROOT / "sentinel_ai.py").read_text(encoding="utf-8")
        compile(source, str(ROOT / "sentinel_ai.py"), "exec")


@unittest.skipUnless(
    DEPENDENCIES_AVAILABLE,
    "NumPy, pandas, and scikit-learn are required for runtime tests",
)
class SyntheticAnalysisTests(unittest.TestCase):
    def test_synthetic_dataset_is_reproducible_and_contains_demo_values(self):
        from sentinel_ai import generate_synthetic_logs

        first = generate_synthetic_logs()
        second = generate_synthetic_logs()
        self.assertTrue(first.equals(second))
        self.assertEqual(len(first), 100)
        self.assertEqual(first.loc[15, "login_attempts"], 45)
        self.assertEqual(first.loc[72, "data_transfer_mb"], 8500)
        self.assertEqual(first.loc[33, "remote_connections"], 95)

    def test_detector_does_not_mutate_input_frame(self):
        from sentinel_ai import detect_threats, generate_synthetic_logs

        logs = generate_synthetic_logs()
        original_columns = list(logs.columns)
        flagged = detect_threats(logs)
        self.assertEqual(list(logs.columns), original_columns)
        self.assertIn("anomaly_score", flagged.columns)
        self.assertTrue((flagged["anomaly_score"] == -1).all())


if __name__ == "__main__":
    unittest.main()
