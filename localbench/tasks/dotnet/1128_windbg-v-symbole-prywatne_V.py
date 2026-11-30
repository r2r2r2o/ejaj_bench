# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=windbg-v-symbole-prywatne
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""windbg-v-symbole-prywatne — WinDbg: nazwy funkcji zasłonięte w analizie zrzutów

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="windbg-v-symbole-prywatne", domain="windbg", level=5,
             tags=["statyczna"],
             title="WinDbg: nazwy funkcji zasłonięte w analizie zrzutów",
             prompt=(
                 "Zespół chce analizować zrzuty z produkcji, ale nie chce udostępniać plików "
                 "diagnostycznych poza firmę. Wyjaśnij, jak pogodzić dokładność analizy z ochroną "
                 "informacji i co się wtedy traci."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["symbol", "pdb", "prywatn", "publiczn"],
                 ["nazw", "funkcj", "pełn", "peln", "szczegół", "szczegol", "struktur", "typ"],
                 ["wewnętrzn", "wewnetrzn", "lokaln", "u siebie", "wewnątrz", "u nas"],
                 ["ślad", "slad", "stos", "ramk", "zrzut", "adres"],
             ]),
             solution=(
                 "Rozdzielić SYMBOLE na PUBLICZNE (z nazwami FUNKCJI i adresami) i PRYWATNE (z "
                 "PEŁNYMI informacjami o TYPACH, STRUKTURACH i zmiennych lokalnych). Wystawia się "
                 "serwer z wersją PUBLICZNĄ, która pozwala odczytać ŚLAD/STOS i ramki, ale nie "
                 "pokazuje wewnętrznych STRUKTUR. Pełną analizę z PRYWATNYMI symbolami prowadzi "
                 "się WEWNĄTRZ firmy na tym samym zrzucie — trzeba tylko zachować zgodność "
                 "identyfikatora kompilacji. Co się traci: analiza na zewnątrz jest ograniczona "
                 "(brak typów, mniej dokładne ramki, brak dostępu do pól), a każda głębsza sprawa "
                 "wymaga przekazania ZRZUTU do środka. Wniosek: to kompromis między dokładnością i "
                 "ochroną, a nie darmowe rozwiązanie."
             ),
             expect="""Rozdział symboli publicznych i prywatnych, serwer publiczny, pełna analiza wewnątrz; traci się typy i szczegóły.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: ślad, slad, stos, ramk, zrzut, adres.""")
]


def fill() -> None:
    register(_T)
