# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-u-ranking-na-zywo
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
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
"""ds-u-ranking-na-zywo — Struktury: ranking aktualizowany tysiące razy na sekundę

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ds-u-ranking-na-zywo", domain="struktury_danych", level=6,
             title="Struktury: ranking aktualizowany tysiące razy na sekundę",
             prompt=(
                 "System gier ma pokazywać sto najlepszych wyników; wyniki napływają nieustannie, "
                 "a tabela musi być zawsze aktualna i tania w utrzymaniu. Opisz dobór struktur i "
                 "ich współpracę."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["kopiec", "stog", "kolejk", "priorytet", "drzew", "uporządkowan", "uporzadkowan"],
                 ["mieszaj", "hash", "słownik", "slownik", "mapa"],
                 ["zbiór", "zbior", "limit", "tysiąc", "najlepsz", "prog"],
                 ["aktualizacj", "zmian", "wstaw", "logarytmicz", "koszt"],
                 ["spójn", "spojn", "stron", "bufor", "odczyt", "widok", "okresow"],
             ]),
             solution=(
                 "MAPA przechowuje aktualny wynik każdego gracza; użyj też uporządkowanej "
                 "strukturze, np. zrównoważonym DRZEWIE według pary (wynik, identyfikator); "
                 "ustal jednoznaczną kolejność remisów. Przy zmianie wyniku usuń stary klucz "
                 "z drzewa, wstaw nowy i zmień mapę jako jedną operację, np. pod blokadą "
                 "lub w pojedynczym wątku. Dotyczy to również zmniejszenia wyniku: struktura "
                 "wszystkich graczy pozwala wtedy znaleźć nową osobę na setnym miejscu. "
                 "Pierwsze 100 najlepszych pozycji można odczytać z drzewa albo publikować WIDOK atomowo "
                 "wraz z każdą zatwierdzoną zmianą, tak by odczyt nie widział starej wersji. "
                 "Okresowe odświeżanie bufora bez synchronizacji daje nieaktualny ranking; "
                 "jest dopuszczalne tylko po uzgodnieniu opóźnienia. Aktualizacja drzewa "
                 "kosztuje O(log n), odczyt setki jest ograniczony rozmiarem wyniku; wymaga "
                 "to pamięci dla wszystkich graczy i synchronizacji aktualizacji i odczytów."
             ),
             expect="""Uporządkowana struktura wyników i mapa graczy, atomowa aktualizacja i publikacja dokładnego widoku; ewentualne opóźnienie wyłącznie za zgodą.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zbiór, zbior, limit, tysiąc, najlepsz, prog.""")
]


def fill() -> None:
    register(_T)
