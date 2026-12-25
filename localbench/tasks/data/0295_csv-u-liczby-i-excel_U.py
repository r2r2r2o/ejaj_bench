# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=csv-u-liczby-i-excel
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""csv-u-liczby-i-excel — CSV: utrata precyzji i format liczb (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="csv-u-liczby-i-excel", domain="csv", level=6, tags=["statyczna"],
             title="CSV: utrata precyzji i format liczb (ultra hard)",
             prompt=(
                 "Eksportujesz CSV z systemu. Kolumna `kwota` ma wartości jak `1.234,56` "
                 "(polski format, przecinek dziesiętny), a kolumna `id` wartości 16-cyfrowe.\n"
                 "a) Co się stanie, gdy plik otworzy Excel z ustawieniami angielskimi?\n"
                 "b) Dlaczego identyfikatory 16-cyfrowe są problemem i jaka jest granica?\n"
                 "c) Podaj dwie naprawy, które zachowują dane."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["tekst", "text", "ciąg znaków", "string"],
                 ["gubi", "traci", "obcina", "zaokrągl", "zaokragl"],
                 ["15 cyfr", "15 znaków", "2^53", "9007199254740992", "precyzj"],
                 ["notacj", "naukow", "1,23e+", "1.23e+"],
                 ["apostrof", "'", "cudzysłów", "cudzyslow", "jako tekst", "typ tekstowy"],
                 ["import", "kreator", "zewnętrzne dane", "zewnetrzne dane", "power query", "get data"],
             ]),
             solution=(
                 'a) Excel z ustawieniami angielskimi potraktuje `1.234,56` jako tekst '
                 '(kropka to separator tysięcy w PL) — kwota nie jest liczbą.\n'
                 'b) Excel trzyma liczby w double: dokładnie 15 cyfr znaczących, powyżej '
                 'tego zaokrągla. Identyfikatory 16-cyfrowe tracą cyfry na końcu i mogą '
                 'przejść w notację naukową (1,23E+15).\n'
                 'c) Naprawy: (1) zamiast otwierać plik dwuklikiem, wczytać go kreatorem importu '
                 '(Power Query) z `id` jako tekst i polskimi ustawieniami dla `kwota`, '
                 '(2) eksportować do XLSX z `id` w komórkach tekstowych i kwotą jako liczbą.'
             ),
             expect="""Excel gubi precyzję powyżej 15 cyfr; naprawy: tekst/apostrof + kreator importu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: notacj, naukow, 1,23e+, 1.23e+.""")
]


def fill() -> None:
    register(_T)
