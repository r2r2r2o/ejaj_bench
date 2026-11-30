# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-h-hash-przebudowa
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
"""ds-h-hash-przebudowa — Struktury: tablica mieszająca gubi wpisy po zapełnieniu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ds-h-hash-przebudowa", domain="struktury_danych", level=4,
             tags=["edge", "statyczna"],
             title="Struktury: tablica mieszająca gubi wpisy po zapełnieniu",
             prompt=(
                 "Wyszukiwanie działa, dopóki elementów jest mało; po pewnym czasie część z nich "
                 "przestaje być znajdowana, choć nigdy nie zostały usunięte. Wyjaśnij przyczynę i "
                 "podaj poprawkę."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["współczynnik", "wspolczynnik", "obciążen", "obciazen", "zapełnien", "zapelnien", "load"],
                 ["przebudow", "rehash", "powiększ", "powieksz", "rozmiar", "dwukrotn"],
                 ["pozycj", "indeks", "miejsc", "kubełk", "kubelk", "numer"],
                 ["klucz", "funkcj", "mieszaj", "wyliczan", "wyliczenie", "przelicz"],
             ]),
             solution=(
                 "Po przekroczeniu założonego WSPÓŁCZYNNIKA OBCIĄŻENIA (zapełnienia) kolizje "
                 "przestają być rzadkie i wyszukiwanie zaczyna trafiać w cudze miejsca. Jeśli "
                 "implementacja powiększa rozmiar, ale nie PRZELICZA od nowa pozycji każdego "
                 "klucza, wpisy zostają w starych POZYCJACH, a nowe trafiają według nowej reguły "
                 "— część KLUCZY jest wtedy nieosiągalna. Poprawka: przy PRZEBUDOWIE utworzyć "
                 "nową tablicę i wstawić do niej wszystkie elementy od zera, licząc dla każdego "
                 "pozycję według nowego ROZMIARU. Weryfikacja: test, który po wielokrotnym "
                 "dodaniu sprawdza, że każdy dodany element jest znajdowany, oraz porównanie "
                 "liczby elementów przed i po przebudowie."
             ),
             expect="""Zmiana rozmiaru bez ponownego przeliczenia pozycji; przebudowa musi wstawić wszystkie elementy według nowego rozmiaru.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: współczynnik, wspolczynnik, obciążen, obciazen, zapełnien, zapelnien, load.""")
]


def fill() -> None:
    register(_T)
