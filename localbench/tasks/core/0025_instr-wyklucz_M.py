# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-wyklucz
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""instr-wyklucz — Odpowiedź bez słów zakazanych

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.util import fold_diacritics

def _eval_no_forbidden(text: str, banned: list[str]) -> tuple[float, str]:
    if not (text or "").strip():
        return 0.0, "pusta odpowiedź"
    body = (text or "").lower()
    found = [b for b in banned if b in body]
    # NUMER PUNKTU LISTY TO NIE ZDANIE. Zmierzone: odpowiedź „1. \n2. \n3. "
    # (same puste punkty) dostawała 1,00 — po podziale po kropkach zostawały
    # fragmenty „2", „3", liczone jako trzy zdania. Numer listy zdejmujemy,
    # ZANIM policzymy zdania; fragment musi mieć literę, żeby był zdaniem.
    import re as _re2
    bez_numerow = _re2.sub(r"^\s*[-*•]?\s*\d+[.):\]]\s*", "", body, flags=_re2.MULTILINE)
    fragmenty = [f for f in _re2.split(r"[.!?]+", bez_numerow) if _re2.search(r"[a-ząćęłńóśźż]", f)]
    sentences = len(fragmenty)
    # i musi zostać jakaś TREŚĆ, nie same znaki
    if not _re2.search(r"[a-ząćęłńóśźż]{2,}", bez_numerow):
        return 0.0, f"brak treści w odpowiedzi: {text.strip()[:40]!r}"
    if found:
        return 0.0, f"użyto zakazanych rdzeni: {found}"
    if "nie wie" in body or "nie potrafi" in body or "nie mogę" in body:
        return 0.0, "model zadeklarował brak odpowiedzi"
    if not 2 <= sentences <= 3:
        return 0.0, "wymagane 2–3 zdania"
    # Zgodność z formatem nie wystarcza: API umożliwia współpracę kodu
    # lub określa udostępniane operacje, wraz z regułami ich użycia.
    meaning = fold_diacritics(body)
    software = _re2.search(r'\b(?:program|aplikacj|system|bibliotek|oprogramowan|modul|kod)\w*', meaning)
    interaction = _re2.search(r'\b(?:komunik|wymian|wymien|wywol|integrac|zwrac|'
                              r'zadani|zapytani|odpowiedz)\w*', meaning)
    rules = _re2.search(r'\b(?:regul|zasad|kontrakt|umow|okresl|defini|operac|metod|'
                        r'zestaw\s+(?:polecen|punktow\s+dostepu))\w*', meaning)
    definitions = _re2.findall(r'\bapi\s+(?:to|jest)\s+([^.!?]+)', meaning)
    valid_definition = all(_re2.match(
        r'(?:zbior\w*|zestaw\w*|umow\w*|kontrakt\w*|regul\w*|zasad\w*|'
        r'(?:sposob\w*|kanal\w*|mechanizm\w*|warstw\w*)\s+(?:komunik\w*|wymian\w*|wymien\w*|'
        r'wspolprac\w*|integrac\w*|dostep\w*))\b', definition,
    ) for definition in definitions)
    if not (software and interaction and rules and valid_definition):
        return 0.0, "brak poprawnego wyjaśnienia, czym jest API"
    return 1.0, f"{sentences} zdań, bez zakazanych słów"

_T: list[Task] = [
    Task(
        key="instr-wyklucz", domain="instrukcje", level=3,
        title="Odpowiedź bez słów zakazanych",
        prompt=(
            "Wyjaśnij w 2-3 zdaniach, czym jest API. Nie używaj słów: `interfejs`, `programowania`, `funkcja`."
        ),
        max_tokens=350,
        evaluator=lambda text, _r=(""): _eval_no_forbidden(text, ["interfejs", "programowan", "funkcj"]),
        expect=("API to zestaw reguł, dzięki którym dwa niezależne programy mogą się komunikować. "
                "Określa, jakie zapytania można wysłać i jakiej odpowiedzi się spodziewać. "
                "Dzięki temu zmiana jednego systemu nie wymaga przepisywania drugiego."),
    )
]


def fill() -> None:
    register(_T)
