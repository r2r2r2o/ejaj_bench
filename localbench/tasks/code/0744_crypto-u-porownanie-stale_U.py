# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-u-porownanie-stale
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
"""crypto-u-porownanie-stale — Kryptografia: weryfikacja znacznika pozwala go zgadnąć bajt po bajcie

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="crypto-u-porownanie-stale", domain="kryptografia", level=6,
             title="Kryptografia: weryfikacja znacznika pozwala go zgadnąć bajt po bajcie",
             prompt=(
                 "Kod sprawdza znacznik uwierzytelniający zwykłym porównaniem i przerywa przy "
                 "pierwszej różnicy; atakujący potrafi odtworzyć poprawny znacznik. Opisz "
                 "mechanizm i pełny zestaw warunków bezpiecznej weryfikacji."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["czas", "czasu", "timing", "opóźnien", "opoznien", "ile trwa", "długośc", "dlugosc"],
                 ["bajt", "znak", "po kolei", "element po elemencie", "pierwsz", "zatrzym", "przerwa"],
                 ["stały czas", "staly czas", "constant time", "porównuj całośc", "porownuj calosc", "bez przerwania"],
                 ["statystyk", "wielu prób", "wielu prob", "uśrednien", "usrednien", "szum", "powtórzen", "powtorzen"],
                 ["najpierw uwierzytelnij", "przed odszyfrowaniem", "przed przetworzeniem", "kolejnośc", "kolejnosc"],
             ]),
             solution=(
                 "Porównanie z PRZERWANIEM przy pierwszej różnicy zdradza pozycję pierwszej "
                 "niezgodności: im więcej pasujących BAJTÓW na początku, tym dłużej trwa "
                 "sprawdzenie. Atakujący wysyła WIELU PRÓB, UŚREDNIA czasy (szum pokonuje się "
                 "liczbą POWTÓRZEŃ), ustala pierwszy bajt, potem drugi — i odtwarza znacznik bez "
                 "znajomości klucza. Rozwiązanie: porównanie w STAŁYM CZASIE, które przechodzi "
                 "całą długość i nie wychodzi wcześniej (różnice kumuluje w zmiennej). Warunki "
                 "bezpiecznej weryfikacji: (1) stały czas porównania; (2) porównanie CAŁEJ "
                 "długości zamiast prefiksu; (3) UWIERZYTELNIANIE PRZED odszyfrowaniem i "
                 "przetwarzaniem, żeby nie zdradzać struktury danych; (4) jednakowy komunikat "
                 "błędu i czas odpowiedzi dla wszystkich przyczyn niepowodzenia, bo inaczej "
                 "różnica zachowania sama w sobie jest wyciekiem."
             ),
             expect="""Czas zdradza pozycję różnicy; porównanie w stałym czasie, pełna długość, weryfikacja przed odszyfrowaniem.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: bajt, znak, po kolei, element po elemencie, pierwsz, zatrzym, przerwa, stały czas, staly czas, constant time, porównuj całośc, porownuj calosc, bez przerwania, statystyk, wielu prób, wielu prob, uśrednien, usrednien, szum, powtórzen, powtorzen.""")
]


def fill() -> None:
    register(_T)
