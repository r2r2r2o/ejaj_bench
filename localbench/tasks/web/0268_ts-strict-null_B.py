# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ts-strict-null
# verifier_kind=exec
# execution_requirement=always
# capability_group=web_api_formaty
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""ts-strict-null — strictNullChecks: bezpieczny dostęp

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

TS_ONLY = "Zwróć tylko kod TypeScript w bloku ```ts, bez wyjaśnień."

def _bez_komentarzy(src: str) -> str:
    """Kod bez komentarzy liniowych i blokowych (regeksy nie punktują komentarzy)."""
    src = re.sub(r"/\*.*?\*/", " ", src, flags=re.S)
    return re.sub(r"(?m)//.*$", " ", src)

def _ts_greet(text: str, _r: str = "") -> tuple[float, str]:
    """F0469: nazwa parametru dowolna (backreferencja), jawny `!` dyskwalifikuje.

    Stary regex oczekiwał literalnie `name`, więc poprawne `who` traciło
    punkty (0.8). Tu: opcjonalny parametr string o dowolnej nazwie + obsługa
    nulla z TĄ nazwą; `!` na parametrze (prompt zakazuje) daje 0.
    """
    body = _bez_komentarzy(text or "")
    if not body.strip():
        return 0.0, "brak kodu w odpowiedzi"
    m = re.search(r"function\s+greet\s*\(\s*(\w+)\?\s*:\s*string", body)
    nazwa = m.group(1) if m else ""
    podpis_ok = bool(m)
    obsluga_ok = bool(nazwa and re.search(
        rf"{re.escape(nazwa)}\s*\?\?|if\s*\(\s*!?{re.escape(nazwa)}\b|"
        rf"{re.escape(nazwa)}\s*===?\s*undefined|{re.escape(nazwa)}\s*\|\|", body))
    # Jawny non-null assertion na parametrze — prompt wprost zakazuje `!`.
    bang = bool(nazwa and re.search(rf"{re.escape(nazwa)}\s*!|!\s*{re.escape(nazwa)}\b\s*[).]", body))
    if bang:
        # `!nazwa` w warunku if to obsługa nulla, nie zakazany `!` — odfiltruj.
        if_only = re.sub(rf"if\s*\(\s*!{re.escape(nazwa)}\b[^)]*\)", " ", body)
        bang = bool(re.search(rf"{re.escape(nazwa)}\s*!", if_only))
    if bang:
        return 0.0, f"jawny `!` na parametrze {nazwa} (prompt zakazuje)"
    # Dobicie 2026-11-24: premia za brak `!` tylko przy pozytywnym sygnale —
    # warunek negatywny nie może dodawać (śmieć „qwerty” zbierał 0.2).
    score = 0.4 * podpis_ok + 0.4 * obsluga_ok + (0.2 if (podpis_ok or obsluga_ok) else 0.0)
    return round(score, 2), (f"podpis={'ok' if podpis_ok else 'NIE'} "
                             f"({nazwa or '?'}) | obsluga={'ok' if obsluga_ok else 'NIE'} | brak `!`=ok")

_T: list[Task] = [
    Task(
        key="ts-strict-null", domain="typescript", level=1, lang="pl",
        title="strictNullChecks: bezpieczny dostęp",
        prompt=(
            "Napisz funkcję `greet`, która przyjmuje opcjonalne imię i zwraca powitanie, a gdy imienia "
            "brak — powitanie ogólne. Kod ma przechodzić `strictNullChecks` i nie używać operatora `!`.\n" + TS_ONLY
        ),
        max_tokens=400, kind="ts",
        evaluator=_ts_greet,
        solution="""
export function greet(name?: string): string {
  return `Cześć, ${name ?? 'gościu'}!`;
}
""",
        expect="""
export function greet(name?: string): string {
  return `Cześć, ${name ?? 'gościu'}!`;
}
""",
    )
]


def fill() -> None:
    register(_T)
