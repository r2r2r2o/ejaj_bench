# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prog-u-limit-pamieci-i-struktura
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""prog-u-limit-pamieci-i-struktura — Programowanie: program działa, ale zabija go limit pamięci (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prog-u-limit-pamieci-i-struktura", domain="programowanie",
             level=6,
             title="Programowanie: program działa, ale zabija go limit pamięci (U)",
             prompt=(
                 "Usługa ma limit 512 MB i przetwarza plik 2 GB linia po linii. Działa, dopóki "
                 "nie włączy się buforowanie wyników w pamięci: wtedy zużycie rośnie liniowo z "
                 "liczbą unikalnych kluczy i proces ginie bez błędu aplikacji. Log kończy się "
                 "nagle, bez wyjątku. Jakie dwa niezależne zjawiska tu zachodzą i co zmienić "
                 "zarówno w strukturach danych, jak i w Obsłudze?"
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["oom", "out of memory", "zabija", "zabity", "zabił", "zabil", "kill", "sigkill"],
                 ["jądro", "jadro", "sigkill", "nie ma wyjątku", "nie zdąży"],
                 ["hasz", "hash", "słownik", "slownik", "kubełk", "kubelk", "narzut"],
                 ["lru", "cap", "przestarzał", "przestarzal", "ograniczy", "cap na"],
                 ["na dysk", "dysku", "sortowan", "zewnętrzn", "zewnetrzn", "strumieniow", "partycj"],
             ]),
             solution=(
                 "Zjawisko pierwsze: STRUKTURA DANYCH rośnie z liczbą UNIKALNYCH KLUCZY, a "
                 "słownik w pamięci ma narzut: każdy wpis to obiekt, wskaźniki, kubełki tablicy "
                 "HASZ — przy milionach kluczy pamięć rośnie szybciej niż same dane. Zjawisko "
                 "drugie: proces NIE ginie z wyjątkiem, bo przy przekroczeniu limitu działa "
                 "JĄDRO SYSTEMU (OOM killer), które wysyła SIGKILL — nie ma szansy na obsługę "
                 "błędu, `try` niczego nie złapie, log urywa się w połowie. To dwa niezależne "
                 "problemy i każdy wymaga innej poprawki. W warstwie danych: (1) OGRANICZYĆ "
                 "rozmiar struktury — trzymać LRU/cap (np. cache z limitem wpisów albo "
                 "przestarzałych wpisów), (2) przenieść stan NA DYSK: sortowanie ZEWNĘTRZNE, "
                 "pliki tymczasowe z partycjonowaniem po haszu, baza tymczasowa (SQLite), "
                 "(3) STRUMIENIOWAĆ i agregować przyrostowo, jeśli da się policzyć wynik bez "
                 "trzymania wszystkich kluczy (przybliżone struktury: HyperLogLog, Count-Min). "
                 "W warstwie obsługi: (1) monitorować zużycie pamięci i samemu kończyć pracę "
                 "elegancko, zanim zabije ją OOM killer, (2) ustawić limit na poziomie aplikacji "
                 "tak, by przekroczenie dawało obsługiwany błąd albo podział pracy na partie, "
                 "(3) dzielić plik na części i przetwarzać niezależnie. Reguła: narzędzie "
                 "„linia po linii” nie gwarantuje stałej pamięci, jeśli w środku budujesz "
                 "nieograniczony słownik."
             ),
             expect="OOM killer daje SIGKILL bez wyjątku; słownik rośnie z unikalnymi kluczami. "
                    "Limit/LRU, dane na dysk lub struktury przybliżone.")
]


def fill() -> None:
    register(_T)
