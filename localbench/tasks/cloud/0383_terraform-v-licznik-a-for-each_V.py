# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=terraform-v-licznik-a-for-each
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
"""terraform-v-licznik-a-for-each — Terraform: kiedy `count`, a kiedy `for_each` (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="terraform-v-licznik-a-for-each", domain="terraform", level=5, tags=["statyczna"],
             title="Terraform: kiedy `count`, a kiedy `for_each` (very hard)",
             prompt=(
                 "Zespół używa wszędzie `count`. Wskaż sytuacje, w których to błąd, i podaj regułę "
                 "wyboru."
             ),
             max_tokens=1050,
             # F0400: zachowane adresy dostają nowe atrybuty, ostatni slot znika;
             # przebudowa sąsiadów zależy od atrybutu (ForceNew), nie jest automatyczna.
             evaluator=must_have([
                 ["for_each", "map", "zbior", "zbiór", "set"],
                 ["indeks", "index", "numer", "pozycj"],
                 ["usuni", "usuwa", "usunięcie", "reindeks", "przesun",
                  "nowe atrybuty", "zachowane adresy", "slot znika", "ostatni slot",
                  "wymian", "ForceNew"],
                 ["klucz", "nazw", "identyfik", "tożsamo", "tozsamo"],
                 ["stabiln", "niezmienn", "powtarzaln", "determinist"],
                 ["warunek", "conditional", "if", "opcjonaln", "warunkow"],
                 ["ForceNew", "zależy od atrybutu", "zalezy od atrybutu",
                  "zależnie od atrybutu", "zaleznie od atrybutu", "wymusza wymianę",
                  "wymusza wymiane", "aktualizacja w miejscu"],
             ]),
             solution=(
                 "`count` jest dobry, gdy liczba jest pochodną WARUNKU (włącz/wyłącz zasób: "
                 "`count = var.enabled ? 1 : 0`) — to warunkowe tworzenie 0 albo 1 sztuki. "
                 "Używanie `count` nad listą "
                 "jest błędem, bo tożsamość opiera się na INDEKSIE: po USUNIĘCIU elementu "
                 "zachowane adresy dostają NOWE ATRYBUTY (wartości sąsiada), ostatni slot "
                 "znika, a każda zmiana atrybutu grozi WYMIANĄ zasobu — czy będzie to "
                 "aktualizacja w miejscu czy przebudowa zależy od ATRYBUTU (np. ForceNew). "
                 "Reguła: dla kolekcji identyfikowanych po KLUCZU (nazwie) używaj `for_each` "
                 "z mapą lub zbiorem — tożsamość jest wtedy STABILNA i niezmiennicza "
                 "względem kolejności."
             ),
             expect="""count do warunkowego włączania; nad listą zachowane adresy dostają nowe atrybuty (wymiana zależy od atrybutu); for_each do kolekcji o stabilnym kluczu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: indeks, index, numer, pozycj.""")
]


def fill() -> None:
    register(_T)
