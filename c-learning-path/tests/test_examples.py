import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CExamplesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.compiler = next((shutil.which(name) for name in ("gcc", "clang", "cc") if shutil.which(name)), None)
        if cls.compiler is None:
            raise RuntimeError("Install a C compiler (gcc or clang) before running these tests")
        cls.temp = tempfile.TemporaryDirectory()
        cls.build = Path(cls.temp.name)
        cls.executables = {}
        sources = list(sorted((ROOT / "examples").glob("*.c"))) + [ROOT / "tests/function_checks.c"]
        for source in sources:
            target = cls.build / (source.stem + ".exe")
            subprocess.run([cls.compiler, "-std=c17", "-Wall", "-Wextra", "-Wpedantic", "-Werror",
                            "-fsanitize=undefined", "-fno-sanitize-recover=all", str(source), "-lm", "-o", str(target)],
                           check=True, capture_output=True, text=True)
            cls.executables[source.stem] = target

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def run_example(self, name, *arguments):
        return subprocess.run([str(self.executables[name]), *map(str, arguments)], capture_output=True, text=True)

    def test_types_and_numeric_input(self):
        self.assertIn("value: 3.50", self.run_example("01_types_io").stdout)
        self.assertIn("value: -2.50", self.run_example("01_types_io", " -2.5 ").stdout)

    def test_invalid_numeric_input(self):
        for value in ["", "NaN", "inf", "2bad", "1e9999"]:
            with self.subTest(value=value):
                result = self.run_example("01_types_io", value)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("finite number", result.stderr)

    def test_conditions_and_loops(self):
        result = self.run_example("02_conditions_loops")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Even sum: 30", result.stdout)
        self.assertIn("Digits in 0: 1 | digits in 2026: 4", result.stdout)

    def test_functions(self):
        self.assertEqual(self.run_example("03_functions").stdout, "gcd(48, 18): 6\np(2): 3.00\n")

    def test_arrays_and_strings(self):
        self.assertEqual(self.run_example("04_arrays_strings").stdout, "Mean: 5.00\nLabel: Physics lab | name length: 7\n")

    def test_vectors_and_matrices(self):
        self.assertEqual(self.run_example("05_vectors_matrices").stdout, "Dot product: 32.00\nTranspose:\n1 4\n2 5\n3 6\n")

    def test_pointers_and_allocated_copy(self):
        self.assertEqual(self.run_example("06_pointers_memory").stdout, "Swapped: 7 3\nScaled: 2 4 6\n")

    def test_structs(self):
        self.assertIn("Measurement mean: 4.00", self.run_example("07_structs").stdout)

    def test_file_statistics(self):
        result = self.run_example("08_files", ROOT / "data/measurements.txt")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "Count: 4\nMean: 2.500000\n")

    def test_empty_invalid_and_nonfinite_file_data(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "input.txt"
            for content in ["", "bad\n", "NaN\n", "1\n2bad\n", "9" * 200 + "\n"]:
                with self.subTest(content=content[:20]):
                    path.write_text(content)
                    result = self.run_example("08_files", path)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("one finite number", result.stderr)

    def test_missing_file(self):
        self.assertNotEqual(self.run_example("08_files", self.build / "missing.txt").returncode, 0)

    def test_output_is_created_once_and_never_replaces_input(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "summary.txt"
            first = self.run_example("08_files", ROOT / "data/measurements.txt", output)
            self.assertEqual(first.returncode, 0, first.stderr)
            before = output.read_text()
            second = self.run_example("08_files", ROOT / "data/measurements.txt", output)
            self.assertNotEqual(second.returncode, 0)
            self.assertEqual(output.read_text(), before)
            input_copy = Path(folder) / "input.txt"
            input_copy.write_text("1\n2\n")
            same_path = self.run_example("08_files", input_copy, input_copy)
            self.assertNotEqual(same_path.returncode, 0)
            self.assertEqual(input_copy.read_text(), "1\n2\n")

    def test_function_boundaries_under_undefined_behaviour_sanitizer(self):
        result = self.run_example("function_checks")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "Function checks passed\n")


if __name__ == "__main__":
    unittest.main()
