# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-u-zanieczyszczenie-testu
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""llm-u-zanieczyszczenie-testu — LLM: zawyżone wyniki testów

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="llm-u-zanieczyszczenie-testu", domain="llm", level=6,
             title="LLM: zawyżone wyniki testów",
             prompt=(
                 "Wyniki modelu na popularnym teście są świetne, ale w praktyce wyraźnie gorsze. "
                 "Podaj przyczyny i sposób weryfikacji."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["zanieczyszczen", "zanieczczen", "contamination", "przeciek"],
                 ["dane treningowe", "trening", "memoriz"],
                 ["held-out", "prywatn", "nowy zbiór", "śwież"],
                 ["parafraz", "przeformułowan", "zmiana formatu"],
                 ["benchmark", "liderboard", "ranking"],
                 ["przypadk", "nietrafion", "pomyłk", "błąd"],
             ]),
             solution=(
                 "Najczęstsza przyczyna to ZANIECZYSZCZENIE (contamination): zadania testu krążyły w internecie i "
                 "trafiły do DANYCH TRENINGOWYCH, więc model je MEMORIZUJE, a nie rozwiązuje. Druga "
                 "przyczyna to dobór — publiczny BENCHMARK przestaje być reprezentatywny, bo "
                 "zespoły optymalizują pod LIDERBOARD. Weryfikacja: sprawdzić odpowiedzi na "
                 "HELD-OUT, świeżym albo PRYWATNYM zbiorze; powtórzyć test na PARAFRAZACH i po "
                 "zmianie FORMATU — jeśli wynik spada gwałtownie, to sygnał memorizacji. Warto też "
                 "ręcznie przejrzeć PRZYPADKI, w których model odpowiedział poprawnie, ale z błędnym "
                 "rozumowaniem."
             ),
             expect="""Contamination z danych treningowych; held-out, parafrazy, inspekcja.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: benchmark, liderboard, ranking, przypadk, nietrafion, pomyłk, błąd.""")
]


def fill() -> None:
    register(_T)
