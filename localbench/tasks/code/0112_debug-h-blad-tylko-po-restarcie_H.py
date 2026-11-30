# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=debug-h-blad-tylko-po-restarcie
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
"""debug-h-blad-tylko-po-restarcie — Debug: błąd tylko po restarcie (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='debug-h-blad-tylko-po-restarcie', domain='debug', level=4, tags=["edge"],
             title='Debug: błąd tylko po restarcie (H)',
             prompt='Testy przechodzą, aplikacja działa, ale po pierwszym restarcie zgłasza błąd inicjalizacji. Co jest najbardziej prawdopodobną przyczyną i jak to znaleźć?',
             max_tokens=900,
             evaluator=must_have([
                 ['kolejności inicjalizacji', 'kolejnosci inicjalizacji', 'statyczne inicjalizatory'],
                 ['stan', 'wspoldzielon', 'współdzielon', 'cache', 'globaln'],
                 ['log', 'dziennik', 'sledz', 'śledź', 'trace'],
                 ['reprodukcj', 'odtworz', 'odtwórz', 'start od zera', 'zimny'],
             ]),
             solution='Skoro błąd występuje TYLKO po restarcie, a nie w testach, to najbardziej prawdopodobna przyczyna jest w KOLEJNOŚCI INICJALIZACJI albo w stanie, który w testach był już ustawiony: (1) zależność między komponentami — coś używa obiektu, zanim ten został utworzony (statyczne inicjalizatory, moduły ładowane w innej kolejności); (2) WSPÓŁDZIELONY STAN lub CACHE, który w ciepłym procesie już istniał, a na zimno jest pusty; (3) konfiguracja wczytywana leniwie — pierwszy test ją ustawił. Metoda: odtwórz ZIMNY START (nowy proces, czysty katalog, świeża baza) i włącz możliwie szczegółowe LOGOWANIE z czasem oraz identyfikatorem wątku; porównaj kolejność zdarzeń między przebiegiem ciepłym i zimnym. Warto też sprawdzić, czy testy nie dzielą stanu między sobą (kolejność wykonania zmienia wynik) — to ten sam błąd w innym miejscu.',
             expect='Błąd zależy od kolejności inicjalizacji albo od ciepłego stanu/cache, którego testy już nie tworzą. Odtwórz zimny start, porównaj logi kolejności, sprawdź dzielony stan między testami.')
]


def fill() -> None:
    register(_T)
