#!/usr/bin/env python3
"""Les anciens points d'entrée doivent refuser sans créer de résultat."""
from pathlib import Path
import os
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent

class PausedWriterEntrypoints(unittest.TestCase):
    def test_refuse_every_legacy_phase_and_theme(self):
        cases = {
            'run_pipeline.py': [[], ['--phase', 'full', '--max-cycles', '20'], ['--from-scratch', '--phase', 'foundation']],
            'writer_new_theme.py': [[], ['theme synthétique'], ['--phase', 'full']],
        }
        with tempfile.TemporaryDirectory() as tmp:
            for name, arguments in cases.items():
                for args in arguments:
                    with self.subTest(script=name, args=args):
                        result = subprocess.run([sys.executable, str(HERE/name), *args], cwd=tmp,
                            env={'PATH': '/usr/bin:/bin', 'PYTHONDONTWRITEBYTECODE': '1'},
                            stdin=subprocess.DEVNULL, capture_output=True, timeout=4)
                        self.assertEqual(result.returncode, 78)
                        self.assertIn(b'REFUS', result.stderr)
                        self.assertEqual(list(Path(tmp).iterdir()), [])

if __name__ == '__main__':
    unittest.main()
