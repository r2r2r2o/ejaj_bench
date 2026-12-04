# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-3-slowa
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":600,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=33d76dc754766318
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""instr-3-slowa — Ścisły limit słów

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _three_words(text: str) -> tuple[float, str]:
    # Odpowiedź może przyjść w bloku kodu — wtedy język z ogrodzenia (```python)
    # jest licznikiem jako CZWARTE „słowo". Ogrodzenia usuwamy PRZED liczeniem.
    body = re.sub(r"```[A-Za-z0-9_+-]*", " ", text or "").replace("`", " ")
    words = re.findall(r"[^\W\d_]+", body.casefold())
    root = r'(?:jasno|ciemno)?(?:niebiesk(?:ie|i|a|iego|iej|im|ą)|błękitn(?:e|y|a|ego|ej|ym|ą))'
    color = any(re.fullmatch(root, word)
                for word in words)
    ok = (len(words) == 3 and color and not {'nie', 'nigdy'}.intersection(words)
          and '?' not in body and not body.rstrip().endswith('.'))
    return (1.0 if ok else 0.0), f"{len(words)} słów: {body.strip()[:60]!r}"

_T: list[Task] = [
    Task(
        key="instr-3-slowa", domain="instrukcje", level=1,
        title="Ścisły limit słów",
        prompt=(
            "Odpowiedz na pytanie: jakiego koloru jest bezchmurne niebo w ciągu dnia?\n"
            "Warunek: dokładnie 3 słowa, bez kropki na końcu."
        ),
        max_tokens=150,
        expect="Niebo jest niebieskie",
        evaluator=lambda text, _r=(""): _three_words(text),
    )
]


def fill() -> None:
    register(_T)
