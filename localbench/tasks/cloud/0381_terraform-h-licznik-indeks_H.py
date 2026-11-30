# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=terraform-h-licznik-indeks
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""terraform-h-licznik-indeks — Terraform: usunięcie elementu z listy (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="terraform-h-licznik-indeks", domain="terraform", level=4, tags=["edge", "statyczna"],
             title="Terraform: usunięcie elementu z listy (hard)",
             prompt=(
                 "Masz `count` nad listą trzech wartości. Po usunięciu środkowej plan chce "
                 "przebudować dwa ostatnie zasoby. Wyjaśnij dlaczego i co zrobić."
             ),
             max_tokens=500,
             # F0400: zachowane [0],[1] dostają nowe atrybuty, slot [2] znika;
             # przebudowa w tym scenariuszu wynika z ForceNew, nie z 'wędrówki'.
             evaluator=must_have([
                 ["indeks", "index", "pozycj", "indeksow"],
                 ["przesun", "przesuwa", "przenumer", "zmienia numer", "nowy indeks",
                  "zostają", "zostaja", "nowe atrybuty", "zmiana atrybutów",
                  "zmiana atrybutow", "slot znika", "zachowane adresy"],
                 ["for_each", "map", "po nazwie", "po kluczu"],
                 ["identyfikacj", "tożsamo", "tozsamo", "adres w stanie", "address"],
                 ["ForceNew", "wymusza wymianę", "wymusza wymiane", "zależy od atrybutu",
                  "zalezy od atrybutu", "zależnie od atrybutu", "zaleznie od atrybutu",
                  "aktualizacja w miejscu"],
             ]),
             solution=(
                 "`count` identyfikuje zasoby INDEKSEM (0, 1, 2) — po usunięciu środkowego elementu "
                 "adresy [0] i [1] ZOSTAJĄ, ale obiekt pod [1] dostaje NOWE ATRYBUTY (wartości "
                 "dawnego [2]); skoro zmieniony atrybut wymusza WYMIANĘ (ForceNew), Terraform "
                 "planuje przebudowę, a nieistniejący już slot [2] jest po prostu usuwany. Dwa "
                 "ostatnie zasoby w planie to więc wymiana [1] i usunięcie [2]. Rozwiązanie: użyć "
                 "`for_each` z MAPĄ (klucz nazwowy), bo wtedy IDENTYFIKACJA idzie po nazwie, "
                 "a usunięcie jednego elementu nie rusza pozostałych."
             ),
             expect="""Zachowane [0],[1] dostają nowe atrybuty (wymiana, bo ForceNew), slot [2] znika; for_each identyfikuje po nazwie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: indeks, index, pozycj, indeksow, identyfikacj, tożsamo, tozsamo, adres w stanie, address.""")
]


def fill() -> None:
    register(_T)
