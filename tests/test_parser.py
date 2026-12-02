import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class TestParser(unittest.TestCase):

    def test_reproducibility(self):
        with tempfile.TemporaryDirectory() as directory:
            subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "src/parse_cards.py"),
                    "--input",
                    str(ROOT / "Data/raw_annotations.jsonl"),
                    "--output",
                    directory
                ],
                cwd=ROOT,
                check=True
            )

            files = [
                "cards.jsonl",
                "candidate_pairs.csv",
                "rejects.csv",
                "reconciliation.csv"
            ]

            for filename in files:
                with self.subTest(filename=filename):
                    original = ROOT / "Output" / filename
                    generated = Path(directory) / filename

                    self.assertEqual(
                        hashlib.sha256(original.read_bytes()).hexdigest(),
                        hashlib.sha256(generated.read_bytes()).hexdigest()
                    )

if __name__ == "__main__":
    unittest.main()
