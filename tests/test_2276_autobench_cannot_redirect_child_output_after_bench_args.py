"""test_2276_autobench_cannot_redirect_child_output_after_bench_args — wyodrębnione z tests/test_wsl_launcher.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import unittest

if __name__ == "__main__":
    unittest.main()


def test_autobench_cannot_redirect_child_output_after_bench_args():
    from tools.uruchom_wsl import plan_args

    for args in (("--bench-args", "--output", "other"), ("--bench-args=--output=other",)):
        with unittest.TestCase().assertRaisesRegex(ValueError, "--output"):
            plan_args(["autobench", "--models-dir", "/models", *args], "test-id")

