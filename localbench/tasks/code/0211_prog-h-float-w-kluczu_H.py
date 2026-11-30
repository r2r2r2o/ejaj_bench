# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prog-h-float-w-kluczu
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
"""prog-h-float-w-kluczu — Programowanie: liczba zmiennoprzecinkowa w kluczu (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='prog-h-float-w-kluczu', domain='programowanie', level=4, tags=["edge"],
             title='Programowanie: liczba zmiennoprzecinkowa w kluczu (H)',
             prompt='Słownik po kluczu 0.1 + 0.2 nie znajduje wpisu dodanego pod kluczem 0.3. Dlaczego i czego użyć zamiast tego?',
             max_tokens=900,
             evaluator=must_have([
                 ['0.30000000000000004', 'binarnie', 'reprezentacji', 'porównuje bity', 'porownuje bity'],
                 ['binarn', 'zmiennoprzecink', 'float', 'double', 'reprezentacj'],
                 ['decimal', 'dziesietn', 'dziesiętn', 'ułamek dziesiętny', 'integer', 'grosz'],
                 ['nie uzywaj', 'nie używa', 'nie nadaje', 'haszowan', 'hash'],
             ]),
             solution='Liczby zmiennoprzecinkowe są zapisane BINARNIE, więc 0,1 i 0,2 nie mają dokładnej reprezentacji — ich suma to 0.30000000000000004, a nie 0.3. Haszowanie liczb zmiennoprzecinkowych porównuje BITY, więc klucz się nie zgadza, mimo że „matematycznie” powinno. Reguła: NIGDY nie używaj float/double jako klucza słownika, identyfikatora ani wartości do porównania na równość. Rozwiązania: (1) Decimal z jawną precyzją (kwoty pieniężne!), (2) liczby CAŁKOWITE w najmniejszej jednostce (GROSZE, centy), (3) przy porównywaniu — tolerancja (abs(a-b) < eps), a nie ==. To ten sam problem, co „suma nie wychodzi do zera” — błąd zaokrąglenia kumuluje się i zależy od kolejności dodawania. W bazach danych odpowiednikiem jest typ NUMERIC/DECIMAL.',
             expect='0.1 + 0.2 to binarnie 0.30000000000000004 — hasz klucza się nie zgadza. Nie używaj float jako klucza: Decimal albo liczby całkowite w groszach, a porównania z tolerancją.')
]


def fill() -> None:
    register(_T)
