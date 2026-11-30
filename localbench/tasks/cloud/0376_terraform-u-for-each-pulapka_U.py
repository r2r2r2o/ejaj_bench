# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=terraform-u-for-each-pulapka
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
"""terraform-u-for-each-pulapka — Terraform: for_each vs count przy usuwaniu (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="terraform-u-for-each-pulapka", domain="terraform", level=6, tags=["statyczna"],
             title="Terraform: for_each vs count przy usuwaniu (ultra hard)",
             prompt=(
                 "Masz trzy instancje utworzone pętlą po pozycji na liście nazw. "
                 "Usuwasz środkową nazwę z listy.\n"
                 "a) Co narzędzie zrobi i dlaczego to groźne?\n"
                 "b) Jak pętla po KLUCZU rozwiązuje problem?\n"
                 "c) Co się dzieje, gdy klucz zmieni wartość?\n"
                 "d) Kiedy pętla po pozycji jest mimo to lepsza?"
             ),
             max_tokens=800,
             # F0400: adresy [0],[1] ZOSTAJĄ (dostają nowe atrybuty), slot [2] znika;
             # aktualizacja czy wymiana zależy od atrybutu (ForceNew) — instancje
             # nie 'wędrują' między adresami ani nie przebudowują się automatycznie.
             evaluator=must_have([
                 ["przebuduj", "odtworzy", "zrekonstruuje", "usuwa i tworzy", "indeks", "wymian"],
                 ["przesunięci", "przesunieci", "przenumerow", "zmiana indeksu", "przesuwa",
                  "zostają", "zostaja", "nowe atrybuty", "slot znika", "[2] znika",
                  "ostatni slot", "zachowane adresy"],
                 ["for_each", "mapy", "mapę", "mape"],
                 ["usuń", "usun", "nowy zasób", "tworzy now", "destroy i create", "zniszcz"],
                 ["tożsamoś", "tozsamosc", "identyfikatorem", "zmiana klucza"],
                 ["kolekcj", "nieuporządkowan", "nieuporzadkowan", "set", "warunkow", "0 lub 1", "włącz/wyłącz"],
                 ["ForceNew", "zależy od atrybutu", "zalezy od atrybutu", "zależnie od atrybutu",
                  "zaleznie od atrybutu", "wymusza wymianę", "wymusza wymiane",
                  "aktualizacja w miejscu", "update in place"],
             ]),
             solution=(
                 'a) `count` wiąże zasoby z INDEKSEM. Po usunięciu środkowej nazwy adresy '
                 '[0] i [1] ZOSTAJĄ zadeklarowane, a slot [2] ZNIKA (jego zasób jest '
                 'usuwany); obiekt pod [1] dostaje NOWE ATRYBUTY (wartości dawnego [2]), '
                 'a czy to będzie aktualizacja w miejscu czy WYMIANA (destroy+create) '
                 'zależy od ATRYBUTU (np. ForceNew) — groźne dla danych i ruchu, bo '
                 'usuwany jest zły zasób.\n'
                 'b) `for_each` wiąże zasób z KLUCZEM (np. nazwą), nie z pozycją — '
                 'usunięcie jednego elementu usuwa tylko jego, reszta zostaje nietknięta.\n'
                 'c) Zmiana klucza = usunięcie starego zasobu i utworzenie nowego '
                 '(klucz JEST tożsamością).\n'
                 'd) `count` jest lepszy dla zasobów „0 albo 1” (warunkowe włączanie) '
                 'i dla nieuporządkowanych zbiorów o równej konfiguracji, gdzie kolejność '
                 'nie ma znaczenia.'
             ),
             expect="""count: zachowane adresy dostają nowe atrybuty, ostatni slot znika (wymiana zależy od atrybutu); for_each wiąże klucz; count dla 0/1.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: usuń, usun, nowy zasób, tworzy now, destroy i create, zniszcz, tożsamoś, tozsamosc, identyfikatorem, zmiana klucza, kolekcj, nieuporządkowan, nieuporzadkowan, set, warunkow, 0 lub 1, włącz/wyłącz.""")
]


def fill() -> None:
    register(_T)
