# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=hurtownia-h-scd1-vs-scd2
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
"""hurtownia-h-scd1-vs-scd2 — Hurtownia: SCD typ 1 vs typ 2 (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="hurtownia-h-scd1-vs-scd2", domain="hurtownia", level=4, tags=["edge", "statyczna"],
             title="Hurtownia: SCD typ 1 vs typ 2 (hard)",
             prompt=(
                 "Klient zmienił nazwę firmy. Kiedy stosujesz SCD typ 1, a kiedy typ 2? "
                 "Podaj konsekwencje dla raportów historycznych."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['nadpisuje w miejscu', 'nadpisanie w miejscu', 'nadpisuje wartość', 'nadpisuje wartosc'],
                 ['nowy wiersz', 'nowym wierszem', 'dopisuje wiersz', 'kolejna wersja', 'kolejną wersję'],
                 ['klucz surogat', 'surrogate', 'klucz sztuczn', 'surogat'],
                 ['stan na dzień', 'stan na dzien', 'wersja obowiązująca', 'wersja obowiazujaca'],
                 ['literówk', 'literowk', 'korekt', 'poprawka', 'literowka'],
             ]),
             solution=(
                 "Typ 1 nadpisuje w miejscu — nadpisuje wartość atrybutu bez historii, prosty i szybki, ale traci "
                 "przeszłość (przeszłe raporty pokażą nową nazwę). Typ 2 dopisuje nowy wiersz "
                 "wersji z okresem ważności (od–do) i flagą bieżącego, więc historia zostaje, "
                 "ale wymaga klucza surogatowego, żeby fakt wskazywał właściwą wersję. Wybór: "
                 "typ 2, gdy raporty muszą pokazywać stan na dzień; typ 1 przy czysto "
                 "korektowych zmianach (literówka)."
             ),
             expect="""Typ 1 nadpisuje (brak historii), typ 2 wersjonuje z okresem i kluczem surogatem.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nadpisuje w miejscu, nadpisanie w miejscu, nadpisuje wartość, nadpisuje wartosc, nowy wiersz, nowym wierszem, dopisuje wiersz, kolejna wersja, kolejną wersję, stan na dzień, stan na dzien, wersja obowiązująca, wersja obowiazujaca, literówk, literowk, korekt, poprawka, literowka.""")
]


def fill() -> None:
    register(_T)
