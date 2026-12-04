"""test_0859_kod_w_drugim_bloku_jest_oceniany — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.quality import _evaluate
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_kod_w_drugim_bloku_jest_oceniany():
    """Model nie musi zmieścić rozwiązania w pierwszym bloku kodu.

    Wada zmierzona: `_evaluate` brał `extract_code(text)` — **pierwszy** blok
    w żądanym języku. Odpowiedź typu „najpierw błędne podejście, potem poprawne"
    dostawała **0,00**, mimo że poprawny kod w niej był. Na `kod-fizzbuzz`:
    `NameError: name 'fizzbuzz' is not defined`, bo do sandboxa szedł blok
    `print(1)`.

    Modele tak robią nagminnie: pokazują „zły przykład", potem rozwiązanie,
    albo rozwiązanie i osobno „przykład użycia". Ocena musi spróbować każdego
    bloku i przyznać punkt, jeśli KTÓRYKOLWIEK przechodzi test.
    """
    from dataclasses import replace
    from localbench.quality import _evaluate
    from localbench.tasks import get_task
    from localbench.util import extract_all_codes

    task = get_task("kod-fizzbuzz")
    assert task is not None
    t = replace(task, python_require_single_block=False)  # test ścieżki bez ścisłego formatu
    ref = getattr(t, "solution", None) or ""
    zly = "```python\nprint(1)\n```"

    # 1) poprawny kod w drugim bloku — musi dostać punkt
    assert _evaluate(t, zly + "\n" + ref, cs_compile=False)[0] == 1.0
    # 2) poprawny kod pierwszy, zły potem — też (nie karzemy za dodatkowy blok)
    assert _evaluate(t, ref + "\n" + zly, cs_compile=False)[0] == 1.0
    # 3) tylko zły kod — 0,00 (poprawka nie może dawać punktów za cokolwiek)
    assert _evaluate(t, zly, cs_compile=False)[0] == 0.0

    # 4) `extract_all_codes` musi widzieć OBA kawałki i nie gubić gołego kodu
    bloki = extract_all_codes(zly + "\n" + ref)
    assert len(bloki) >= 2, f"widzi tylko {len(bloki)} blok(i): {[b[:30] for b in bloki]}"
    assert any("fizzbuzz" in b for b in bloki), "poprawny kod nie trafił do kandydatów"

    # 5) żaden „pusty" program nie może teraz przechodzić
    for nic in ("```python\nprint(1)\n```", "```python\npass\n```",
                "```python\nx=1\n```", "```python\nprint('PASS')\n```"):
        assert _evaluate(t, nic, cs_compile=False)[0] == 0.0, f"przechodzi: {nic!r}"

