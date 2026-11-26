"""Numeric result binding for probability questions with written explanations."""
from fractions import Fraction
import re

from localbench.static_eval import must_have
from localbench.util import _fold_rejection, _rejected_mention, is_global_flip

_VALUE = r"[+-]?\d{1,18}(?:\s*/\s*\d{1,18}|[.,]\d{1,18})?(?:[ \t]*%)?"
_TOKEN = re.compile(rf"(?<![\w./,+-]){_VALUE}(?!\w|[/.,]\d)")
_RESULT = re.compile(
    rf"(?<!\w)(?:p(?:\([^()\n]{{1,100}}\))?\s*[=:]|"
    rf"(?:wynik|odpowiedz|prawdopodobienstwo)(?:\s+(?:to|wynosi)|\s*[:=]))"
    rf"[ \t]*({_VALUE})(?!\w|[/.,]\d)(?!\s*[·×*/])"
)


def probability_result(text: str, expected: Fraction, tolerance: Fraction = Fraction(0)) -> bool:
    """Prefer explicit conclusions over intermediate fractions; exact rational forms compare exactly."""
    if is_global_flip(text):
        return False
    body = _fold_rejection(text).replace('`', '')

    def value(raw: str) -> Fraction | None:
        cleaned = ''.join(raw.split()).replace(',', '.')
        try:
            number = Fraction(cleaned.rstrip('%'))
            return number / 100 if cleaned.endswith('%') else number
        except (ValueError, ZeroDivisionError):
            return None

    def matches(raw: str) -> bool:
        number = value(raw)
        if number is None:
            return False
        if '/' in raw or number.denominator == 1:
            return number == expected
        return abs(number - expected) <= tolerance

    def asserted(match: re.Match, group: int) -> bool:
        start, end = match.span(group)
        return not _rejected_mention(body[max(0, start - 30):start], body[end:end + 30])

    explicit = [m[1] for m in _RESULT.finditer(body) if asserted(m, 1)]
    if explicit:
        return all(matches(raw) for raw in explicit)
    return any(matches(m[0]) and asserted(m, 0) for m in _TOKEN.finditer(body))


def probability_with_reason(numerator: int, denominator: int, groups: list[str | list[str]], *,
                            tolerance: Fraction = Fraction(0)):
    explains = must_have(groups)
    expected = Fraction(numerator, denominator)

    def evaluate(text: str, reference: str = "") -> tuple[float, str]:
        reason, detail = explains(text, reference)
        if probability_result(text, expected, tolerance):
            return (1 + reason) / 2, detail
        return reason / 2, f"brak poprawnego wyniku {expected}; {detail}"

    evaluate.requires = explains.requires  # type: ignore[attr-defined]
    return evaluate
