# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fiz-v-dwuznaczny-uklad-sil
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""fiz-v-dwuznaczny-uklad-sil — Fizyka: siła tarcia w kierunku ruchu (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="fiz-v-dwuznaczny-uklad-sil", domain="fizyka", level=5, tags=["edge"],
             title="Fizyka: siła tarcia w kierunku ruchu (V)",
             prompt=(
                 "Skrzynia leży na nieruchomej platformie, która zaczyna przyspieszać poziomo. "
                 "Skrzynia jedzie razem z nią, nie ślizgając się. Wyjaśnij, jaka siła nadaje "
                 "skrzyni przyspieszenie, w którą stronę działa i od czego zależy jej maksymalna "
                 "wartość."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["tarcie", "tarcia", "tarcie statyczn", "tarcie statyczne", "siła tarcia", "sila tarcia"],
                 ["statyczn", "statyczne", "statycznego", "spoczynk"],
                 ["współczynnik", "wspolczynnik", "mu", "μ", "nacisk", "nacisk"],
                 ["m·g", "m g", "mg", "grawitacj", "ciężar", "ciezar", "normaln"],
                 ["stronę przyspieszenia", "strone przyspieszenia", "kierunku przyspieszenia",
                  "zgodnie z przyspieszeniem", "do przodu", "naprzód", "naprzod"],
             ]),
             solution=(
                 "Skrzynię przyspiesza TARCIE STATYCZNE między nią a platformą — jedyna pozioma "
                 "siła, jaka na nią działa. Działa w STRONĘ PRZYSPIESZENIA (do przodu, w kierunku "
                 "ruchu platformy), bo bez niego skrzynia zostałaby w tyle. Mylące jest to, że "
                 "tarcie kojarzy się z hamowaniem — tutaj jest siłą napędową, bo to platforma "
                 "„ucieka” spod skrzyni. Wartość tarcia dobiera się sama do potrzeb, aż do "
                 "GRANICY: maksimum to `μ · N`, gdzie N to NACISK (przy poziomej platformie "
                 "`N = m·g`), więc maksymalne przyspieszenie to `μ·g`. Jeśli platforma "
                 "przyspiesza mocniej, tarcie STATYCZNE nie wystarcza i skrzynia zaczyna się "
                 "ŚLIZGAĆ — wtedy działa tarcie kinetyczne, zwykle mniejsze (`μk < μs`). "
                 "Kluczowe: tarcie statyczne nie ma stałej wartości, tylko górną granicę."
             ),
             expect="Siłą jest tarcie statyczne, działa w kierunku przyspieszenia; maksimum μ·N = μ·m·g, "
                    "czyli limit przyspieszenia μ·g; potem poślizg.")
]


def fill() -> None:
    register(_T)
