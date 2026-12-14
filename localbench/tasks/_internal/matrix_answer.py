"""Odczyt zadeklarowanego wyniku macierzowego 2×2 z dokładnymi współczynnikami."""

import re
from fractions import Fraction

from localbench.answer_fields import normalize_tex_fractions, presentation_text, scalar
from localbench.tasks._internal.single_answer import CORRECTION
from localbench.util import fold_diacritics

_TEX = re.compile(r'\\begin\{([bpv]?matrix)\}(.*?)\\end\{\1\}', re.S)
_MATRIX = re.compile(r'\[\s*\[([^\[\]]+)\]\s*[,;]\s*\[([^\[\]]+)\]\s*\]')
_SCALE = re.compile(r'([+-]?\d{1,40}(?:[.,]\d{1,40}|\s*/\s*\d{1,40})?)\s*(?:[·*×]\s*)?')
_CALCULATION = re.compile(r'[\d.,\s()^²³⁴+*/×·-]+')
_AMBIGUOUS = re.compile(r'\b(?:lub|albo|czy|ewentualnie)\b')
_END = re.compile(r'\.(?=\s|$)|[;\n](?=\s*[a-z])')

Matrix2 = tuple[Fraction, Fraction, Fraction, Fraction]


def _row(text: str) -> tuple[Fraction, Fraction] | None:
    # Przecinek może być separatorem elementów lub częścią liczby dziesiętnej.
    separators = list(re.finditer(r';|,(?=\s)', text)) or list(re.finditer(',', text))
    values = []
    for separator in separators:
        left = scalar(text[:separator.start()])
        right = scalar(text[separator.end():])
        if left is not None and right is not None:
            values.append((left, right))
    return values[0] if len(values) == 1 else None


def _matrix_term(term: str) -> Matrix2 | None:
    matrix = _MATRIX.search(term)
    if not matrix or term[matrix.end():].strip():
        return None
    prefix = term[:matrix.start()].strip()
    factor = Fraction(1)
    if prefix:
        match = _SCALE.fullmatch(prefix)
        factor = scalar(match[1]) if match else None
    top, bottom = _row(matrix[1]), _row(matrix[2])
    if factor is None or top is None or bottom is None:
        return None
    return tuple(value * factor for value in (*top, *bottom))


def _intermediate(term: str) -> bool:
    matrices = list(_MATRIX.finditer(term))
    if len(matrices) == 2:
        return not term[:matrices[0].start()].strip() and not term[matrices[1].end():].strip() and bool(
            re.fullmatch(r'\s*[·*×]?\s*', term[matrices[0].end():matrices[1].start()])
        )
    if len(matrices) != 1 or matrices[0][0] != term.strip():
        return False
    rows = [row.split(',') for row in matrices[0].groups()]
    return all(len(row) == 2 and all(_CALCULATION.fullmatch(cell) for cell in row) for row in rows) and any(
        re.search(r'[+*/×·^]|(?<=\d)-', cell) for row in rows for cell in row
    )


def matrix_answer(text: str, label: re.Pattern, *, other_labels: re.Pattern | None = None,
                  allow_bare: bool = False) -> Matrix2 | None:
    """Wymaga jednego zgodnego wyniku; dopuszcza obliczenia przed konkretną macierzą."""
    body = fold_diacritics(normalize_tex_fractions(presentation_text(text))).casefold()
    body = body.replace(r'\left', '').replace(r'\right', '').replace(r'\cdot', '·').replace(r'\times', '×')
    body = _TEX.sub(lambda match: '[' + ','.join('[' + row.replace('&', ';').strip() + ']'
                                               for row in match[2].split(r'\\')) + ']', body)
    corrections = list(CORRECTION.finditer(body))
    if corrections:
        body = body[corrections[-1].end():].strip()
    labels = list(label.finditer(body))
    if labels:
        regions = [body[match.end():end] for match, end in zip(labels, [*(m.start() for m in labels[1:]), len(body)])]
    elif allow_bare or corrections:
        regions = [body]
    else:
        return None

    results = []
    for region in regions:
        if other_labels and (other := other_labels.search(region)):
            region = region[:other.start()]
        field = _END.split(region.strip(), maxsplit=1)[0].strip().rstrip(',;').rstrip()
        field = re.split(r'\s+(?:[—–]|(?:bo|gdyz|poniewaz)\b)|\s+\([a-z]', field, maxsplit=1)[0]
        if _AMBIGUOUS.search(field):
            return None
        *steps, conclusion = field.split('=')
        result = _matrix_term(conclusion.strip())
        if result is None or any(_matrix_term(step.strip()) != result and not _intermediate(step)
                                 for step in steps):
            return None
        results.append(result)
    return results[0] if results and all(result == results[0] for result in results) else None
