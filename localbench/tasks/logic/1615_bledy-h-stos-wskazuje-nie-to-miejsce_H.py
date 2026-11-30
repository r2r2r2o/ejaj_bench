# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bledy-h-stos-wskazuje-nie-to-miejsce
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""bledy-h-stos-wskazuje-nie-to-miejsce — Błędy: stos wywołań wskazuje niewinną funkcję (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bledy-h-stos-wskazuje-nie-to-miejsce", domain="bledy", level=4,
             tags=["edge"],
             title="Błędy: stos wywołań wskazuje niewinną funkcję (H)",
             prompt=(
                 "Program wywala się w funkcji pomocniczej `kopiuj()`, która w testach działa "
                 "bez zarzutu. Komunikat mówi o segfault tam, ale przyczyna jest wcześniej. "
                 "Wyjaśnij, jak to możliwe, i jak szukać prawdziwego miejsca."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["pamięc", "pamiec", "sterta", "heap", "stos", "naruszen"],
                 ["wcześniej", "wczesniej", "wcześniejsz", "wczesniejsz", "poprzedni", "innym miejscu"],
                 ["optymalizacj", "-o2", "-o3", "inlin", "wstawien", "reorder", "przestaw"],
                 ["wykrywacz", "sanitizer", "asan", "valgrind", "debuger", "gdb", "asercj", "aserc"],
                 ["natychmiast", "od razu", "w miejscu zapisu", "przy zapisie", "wykryje w miejscu"],
             ]),
             solution=(
                 "Segfault w `kopiuj()` najczęściej znaczy, że PAMIĘĆ została zepsuta WCZEŚNIEJ "
                 "(zapis poza bufor, zwolnienie i ponowne użycie), a `kopiuj()` jest tylko pierwszą "
                 "funkcją, która na zniszczonych danych się przewraca. Do tego dochodzi "
                 "OPTYMALIZACJA i INLINING: kompilator z `-O2` wstawia funkcje w siebie i "
                 "przestawia kod, więc adres w śladzie stosu nie odpowiada źródłu (stąd „niewinna” "
                 "funkcja w komunikacie). Szukanie: WYKRYWACZ pamięci (AddressSanitizer, Valgrind) "
                 "zamiast czytania śladu — wskaże MIEJSCE ZAPISU, a nie miejsce odczytu, czyli "
                 "prawdziwą przyczynę NATYCHMIAST, zamiast po fakcie. Dodatkowo: kompilacja z "
                 "symbolami (`-g`), asercje na zakresy i testy pod sanitizerem w CI."
             ),
             expect="""Uszkodzenie pamięci nastąpiło wcześniej; optymalizacja/inlining zniekształca ślad; AddressSanitizer/Valgrind wskazują miejsce zapisu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: natychmiast, od razu, w miejscu zapisu, przy zapisie, wykryje w miejscu.""")
]


def fill() -> None:
    register(_T)
