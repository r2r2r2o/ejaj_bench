# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-v-ograniczenie-formatu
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
"""instr-v-ograniczenie-formatu — Instrukcje: lista bez czasowników (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="instr-v-ograniczenie-formatu", domain="instrukcje", level=5, tags=["statyczna"],
             title="Instrukcje: lista bez czasowników (very hard)",
             prompt=(
                 "Podaj trzy powody, dla których warto pisać testy, ale bez użycia czasowników. "
                 "Jak to zrobić i gdzie jest granica wykonalności?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['nominalizacj', 'rzeczownikow', 'formie rzeczownikow', 'rzeczownikowa', 'odczasownikow'],
                 ['orzeczen', 'orzeczenia', 'bez czasownikow', 'wyrażenia rzeczownikowe'],
                 ['niezręczn', 'niezreczn', 'nienaturaln', 'sztuczn', 'trudny', 'zubaz'],
                 ['kompromis', 'granic', 'częściow', 'czesciow', 'uproszczen', 'nie absolutn'],
             ]),
             solution=(
                 "Sztuczka: budować wyrażenia RZECZOWNIKOWE (nominalizacja) zamiast ORZECZEŃ — "
                 "np. „wykrywanie regresji”, „ochrona przed błędami”, „bezpieczeństwo zmian” "
                 "zamiast „wykrywają”, „chronią”, „zabezpieczają”. Granica: bez CZASOWNIKÓW tekst "
                 "staje się TRUDNY i NIEZRĘCZNY, więc zwykle da się to utrzymać tylko w krótkiej "
                 "liście. Rozsądny KOMPROMIS to forma nominalna, a nie absolutny zakaz — "
                 "całkowite jego przestrzeganie wymaga UPROSZCZEŃ, które zubażają treść."
             ),
             expect="""Nominalizacja (rzeczowniki odczasownikowe); granica = niezręczność i uproszczenia.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: orzeczen, orzeczenia, bez czasownikow, wyrażenia rzeczownikowe.""")
]


def fill() -> None:
    register(_T)
