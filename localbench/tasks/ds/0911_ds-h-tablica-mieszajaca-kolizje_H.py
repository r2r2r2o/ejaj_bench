# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-h-tablica-mieszajaca-kolizje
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
"""ds-h-tablica-mieszajaca-kolizje — Struktury danych: kolizje a czas (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='ds-h-tablica-mieszajaca-kolizje', domain='struktury_danych', level=4, tags=["edge"],
             title='Struktury danych: kolizje a czas (H)',
             prompt='Tablica mieszająca z 10 000 elementów i 10 000 kubełków działa szybko, a po dodaniu 100 000 elementów operacje zwalniają. Jaki parametr o tym decyduje i co go naprawia?',
             max_tokens=900,
             evaluator=must_have([
                 ['wspolczynnik', 'współczynnik', 'load factor', 'wypełnien', 'wypelnien'],
                 ['kolizj', 'kubełk', 'kubelk'],
                 ['rehash', 'przebudow', 'powiększ', 'powieksz'],
                 ['o(1)', 'stały', 'staly', 'amortyzowan'],
             ]),
             solution='Decyduje WSPÓŁCZYNNIK WYPEŁNIENIA: liczba elementów podzielona przez liczbę kubełków. Przy założeniu, że wszystkie dodane klucze są nowe, a liczba kubełków bez zmian, po dodaniu 100 000 do 10 000 mamy 110 000 / 10 000 = 11. W hashowaniu z łańcuchami oznacza to średnio 11 elementów na kubełek, nie 11 w każdym. Większe obciążenie sprzyja dłuższym łańcuchom KOLIZJI. REHASH do większej tablicy zmniejsza obciążenie; jakość hash i rozkład kluczy również są istotne, a zmiana rozmiaru nie zawsze rozwiąże zły rozkład. O(1) AMORTYZOWANYM jest typowym oczekiwanym kosztem przy odpowiednich założeniach, nie gwarancją dla każdej tablicy.',
             expect='Współczynnik wypełnienia (load factor); po przekroczeniu progu operacje schodzą z O(1) przez kolizje. Naprawa: rehash/powiększenie tablicy (albo lepsza funkcja mieszająca).')
]


def fill() -> None:
    register(_T)
