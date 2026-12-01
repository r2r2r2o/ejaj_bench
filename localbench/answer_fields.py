"""Small, explicit answer parsers. No number search in unrelated prose or eval()."""
from __future__ import annotations

from fractions import Fraction
import re

from .util import fold_diacritics


def presentation_text(text: str) -> str:
    """Remove presentation markup without normalizing decimal/list separators."""
    body = re.sub(r'(?m)^\s*```[\w+-]*[ \t]*$', '', text or '')
    body = body.replace('`', '').replace('**', '').replace('__', '').replace('$', '')
    for token in (r'\(', r'\)', r'\[', r'\]'):
        body = body.replace(token, '')
    return body.replace('−', '-').strip()


def normalize_tex_fractions(text: str) -> str:
    return re.sub(r'\\(?:frac|dfrac|tfrac)\s*\{\s*([+-]?\d{1,40})\s*\}\s*'
                  r'\{\s*([+-]?\d{1,40})\s*\}', r'\1/\2', text or '')


def scalar(text: str, *, reduced_fraction: bool = False) -> Fraction | None:
    token = normalize_tex_fractions(presentation_text(text)).replace(r'\%', '%')
    box = re.fullmatch(r'\\boxed\s*\{([^{}]*)\}', token)
    if box:
        token = box[1].strip()
    ratio = re.fullmatch(r'([+-]?\d{1,40})\s*/\s*([+-]?\d{1,40})', token)
    if ratio:
        n, d = int(ratio[1]), int(ratio[2])
        if d == 0:
            return None
        value = Fraction(n, d)
        return None if reduced_fraction and (n, d) != (value.numerator, value.denominator) else value
    if not reduced_fraction and re.fullmatch(r'[+-]?\d{1,40}(?:[.,]\d{1,40})?\s*%?', token):
        value = Fraction(token.rstrip('%').strip().replace(',', '.'))
        return value / 100 if token.endswith('%') else value
    return None


def labelled_values(text: str, labels: tuple[str, ...], *, separator: str = r'[:=]',
                    inline_comma: bool = False) -> dict[str, list[str]]:
    """Read explicit fields. Duplicate fields remain visible to the caller.

    Semicolons, newlines and sentence boundaries allow multiple fields. A comma
    is a delimiter only when followed by another declared field (so 1,0 is safe).
    """
    body = fold_diacritics(presentation_text(text)).casefold()
    options = '|'.join(map(re.escape, labels))
    delim = r'(?<=\n)|(?<=;)|(?<=\.)' + (r'|(?<=,)' if inline_comma else '')
    pattern = rf'(?:^|{delim})[ \t]*(?:[-*•][ \t]+)?({options})[ \t]*{separator}[ \t]*'
    fields: dict[str, list[str]] = {}
    matches = list(re.finditer(pattern, body))
    for i, match in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
        chunk = body[match.end():end]
        if inline_comma and i + 1 < len(matches) and chunk.endswith(','):
            chunk = chunk[:-1]
        value = re.split(r'[\n;]|\.(?!\d)', chunk, maxsplit=1)[0].strip()
        fields.setdefault(match[1], []).append(value)
    return fields


def agreed(values: list[str], parse):
    """Accept only an unambiguous series of equivalent, parseable values."""
    parsed = [parse(value) for value in values]
    if parsed and parsed[0] is not None and all(value == parsed[0] for value in parsed):
        return parsed[0]
    return None