"""No dependencies beyond Python stdlib."""
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("tasklabels", Path(__file__).resolve().parents[1] / "tasklabels.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class TaskLabelTests(unittest.TestCase):
    def test_trim_and_lower(self):
        self.assertEqual(module.normalize_label("  Hello!  "), "hello")

    def test_truncates(self):
        self.assertEqual(len(module.normalize_label("X" * 50)), 32)

    def test_status(self):
        self.assertEqual(module.task_status("Demo", "open"), "demo: open")

    def test_invalid_state(self):
        with self.assertRaises(ValueError):
            module.task_status("Demo", "deleted")

    def test_non_text(self):
        with self.assertRaises(TypeError):
            module.normalize_label(None)


if __name__ == "__main__":
    unittest.main()
