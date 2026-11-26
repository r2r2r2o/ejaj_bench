"""Adapt numeric LaTeX fractions to the existing probability graders."""
from __future__ import annotations

import re
from collections.abc import Callable


_FRACTION = re.compile(r"\\[dt]?frac\s*\{\s*(-?\d{1,18})\s*\}\s*\{\s*(\d{1,18})\s*\}")
_MATH_DELIMITER = re.compile(r"\\[()\[\]]")


def accept_latex_fraction(
    grade: Callable[[str, str], tuple[float, str]],
) -> Callable[[str, str], tuple[float, str]]:
    def evaluate(text: str, reference: str = "") -> tuple[float, str]:
        normalized, count = _FRACTION.subn(r"\1/\2", text or "")
        if count:
            normalized = _MATH_DELIMITER.sub("", normalized)
        return grade(normalized, reference)

    return evaluate
