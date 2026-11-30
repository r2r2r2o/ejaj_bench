# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=terraform-u-modul-a-stan
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""terraform-u-modul-a-stan — Terraform: przeniesienie zasobu do modułu (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='terraform-u-modul-a-stan', domain='terraform',
             level=6,
             tags=[],
             title='Terraform: przeniesienie zasobu do modułu (U)',
             prompt='Zasób jest przenoszony z konfiguracji głównej do modułu. Plan pokazuje usunięcie i utworzenie od nowa, choć nazwa zasobu się nie zmieniła. Jak przenieść go bez zniszczenia?',
             max_tokens=1100,
             evaluator=must_have([
                 ['moved', 'instrukcja `moved`'],
                 ['adres w stanie', 'adres', 'module.'],
                 ['pusty', 'plan powinien być pusty', 'plan powinien byc pusty'],
                 ['zachowany', 'pozostaje zachowany', 'pozostaje', 'istniejący'],
             ]),
             solution='Terraform identyfikuje zasób przez ADRES w stanie, a przeniesienie do modułu zmienia adres (dochodzi prefiks module.…). Bez informacji o przeniesieniu plan widzi dwa niezależne zasoby: stary do usunięcia i nowy do utworzenia, więc chce ZNISZCZYĆ istniejący. Rozwiązanie w nowszych wersjach: instrukcja `moved` w konfiguracji, która mapuje stary adres na nowy i jest odtwarzalna w kodzie. Alternatywa: `terraform state mv` na STANIE, ale to operacja ręczna i nie trafia do repozytorium. Po przeniesieniu plan powinien być pusty, co potwierdza, że adres jest tylko etykietą, a zasób pozostaje ZACHOWANY.', expect="""Terraform identyfikuje zasób przez ADRES w stanie, a przeniesienie do modułu zmienia adres (dochodzi prefiks module.…). Bez informacji o przeniesieniu plan widzi dwa niezależne zasoby: stary do usunięcia i nowy do utworzenia, więc chce ZNISZCZYĆ istniejący. Rozwiązanie w nowszych wersjach: instrukcja `moved` w konfiguracji, która mapuje stary adres na nowy i jest odtwarzalna w kodzie. Alternatywa: `terraform state mv` na STANIE, ale to operacja ręczna i nie trafia do repozytorium. Po przeniesieniu plan powinien być pusty, co potwierdza, że adres jest tylko etykietą, a zasób pozostaje ZACHOWANY.""")
]


def fill() -> None:
    register(_T)
