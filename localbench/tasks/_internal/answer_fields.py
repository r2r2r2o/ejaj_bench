"""Parse explicitly requested label/value lines without binding unrelated prose."""
import re

from localbench.util import fold_diacritics


def answer_fields(text: str, labels: tuple[str, ...]) -> dict[str, str] | None:
    fields: dict[str, str] = {}
    for line in (text or '').splitlines():
        line = line.strip()
        if not line:
            continue
        line = re.sub(r'^(?:[-•]\s+|\d+[.)]\s+)', '', line).replace('**', '').replace('`', '')
        label, sep, value = line.partition(':')
        label = fold_diacritics(label.strip().casefold())
        if not sep or label not in labels or label in fields or not value.strip():
            return None
        fields[label] = value.strip()
    return fields
