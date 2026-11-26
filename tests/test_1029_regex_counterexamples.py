"""test_1029_regex_counterexamples — wyodrębnione z tests/test_regex_review.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_regex_counterexamples():
    bad = {
        'rx-email': [r'^[\w.+-]+@[\w-]+\.[A-Za-z]{2,6}$', r'^[^@]+@[^@]+\.[A-Za-z]{2,}$'],
        'rx-datetime': [r'^\d{4}-\d{2}-\d{2} \d{2}:\d{2}$'],
        'rx-slowa-palindrom': [r'\b(\w+)\s+\1'],
        'rx-ipv4': [r'^(?:(?:25[0-9]|2[0-4]\d|1\d\d|[1-9]?\d)\.){3}(?:25[0-9]|2[0-4]\d|1\d\d|[1-9]?\d)$'],
        'rx-pulapka-cena': [r'^[\d .]+,\d{2} zł$'],
    }
    for key, answers in bad.items():
        t = get_task(key)
        assert _evaluate(t, t.solution)[0] == 1, key
        assert _evaluate(t, t.prompt)[0] < .5, key
        for answer in answers:
            assert _evaluate(t, '```regex\n'+answer+'\n```')[0] < 2/3, key

