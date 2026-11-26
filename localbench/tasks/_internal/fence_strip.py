"""Zdejmowanie ogrodzenia ``` przed evaluatorami parsującymi cały tekst.

Dobicie 2026-11-24: 15 evaluatorów review (linie/format/fullmatch) dawało 1.0
gołemu wzorcowi, ale 0.0 po opakowaniu w ```python — a tak właśnie owija wzorce
`test_reference_answers_score_high`. Ogrodzenie to opakowanie, nie treść
(HEAD-owe `must_have` też je ignoruje), więc zdejmujemy je przed oceną.
Jawna lista kluczy; `attach()` idzie OSTATNIE w `_load()`.
"""
from __future__ import annotations

import re

KEYS = (
    'wiedza-stolice', 'wiedza-daty', 'rozum-logika', 'rozum-ciag',
    'pl-ortografia', 'pl-poprawnosc', 'en-grammar-tense', 'en-phrasal',
    'clean-naming', 'llm-uwaga', 'rx-nazwane-grupy', 'js-closure',
    'edge-falsy-zero', 'basic-token', 'tool-ssh-klucze',
)


def _bez_ogrodzenia(text: str) -> str:
    t = text or ''
    # Tylko gdy ogrodzenie OBEJMUJE całość — wewnętrzny blok (np. ```js
    # we wzorcu js-closure) jest treścią i nie wolno go wycinać.
    m = re.fullmatch(r'\s*```[a-zA-Z0-9_+-]*\s*\n(.*?)```\s*', t, flags=re.S)
    return m.group(1) if m else t


def strip_fence(base):
    def ev(text, reference=''):
        return base(_bez_ogrodzenia(text), reference)
    _req = getattr(base, 'requires', None)
    if _req is not None:
        ev.requires = _req
    if getattr(base, 'requires_exec', False):
        ev.requires_exec = True
    return ev


def attach(tasks) -> None:
    by_key = {t.key: t for t in tasks}
    for k in KEYS:
        by_key[k].evaluator = strip_fence(by_key[k].evaluator)
