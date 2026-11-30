# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kod-h-idempotentny-klucz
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
"""kod-h-idempotentny-klucz — Kod: idempotentny klucz żądania (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='kod-h-idempotentny-klucz', domain='kod', level=4, tags=["edge"],
             title='Kod: idempotentny klucz żądania (H)',
             prompt='Dwa identyczne żądania HTTP wysłano równocześnie i powstały dwa zamówienia. Jaki mechanizm ma to zatrzymać po stronie serwera i dlaczego sam warunek „sprawdź, czy istnieje” nie wystarcza?',
             max_tokens=900,
             evaluator=must_have([
                 ['klucz idempotentno', 'idempotency', 'idempotent'],
                 ['wyścig', 'równolegle', 'rownolegle', 'atomow', 'transakcj'],
                 ['unikaln', 'unique', 'ograniczeni', 'constraint', 'indeks'],
                 ['zapamiętan', 'ten sam wynik', 'odpowiedź z cache', 'odpowiedz z cache'],
             ]),
             solution='Potrzebny jest KLUCZ IDEMPOTENTNOŚCI: klient nadaje żądaniu własny identyfikator, a serwer zapisuje wynik pod tym kluczem i przy powtórzeniu zwraca ZAPAMIĘTANĄ ODPOWIEDŹ, nie tworząc nowej encji. Samo „sprawdź, czy istnieje” nie wystarcza, bo między sprawdzeniem a zapisem jest okno WYŚCIGU — dwa równoległe żądania oba zobaczą „nie ma”, oba utworzą zamówienie. Rozwiązanie: UNIKALNY OGRANICZNIK (indeks) na kluczu w bazie, a zapis w JEDNEJ transakcji/operacji ATOMOWEJ: drugie żądanie dostaje błąd naruszenia ograniczenia i wtedy czyta istniejący rekord. Klucz musi być nadany przez KLIENTA (losowy UUID albo hash treści), bo serwer nie odróżni intencjonalnego powtórzenia od pomyłki. Warto też ustalić czas życia klucza i zakres (per użytkownik).',
             expect="""Klucz idempotentności + unikalny ogranicznik w bazie w jednej transakcji; „sprawdź, czy istnieje” ma wyścig między odczytem a zapisem.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zapamiętan, ten sam wynik, odpowiedź z cache, odpowiedz z cache.""")
]


def fill() -> None:
    register(_T)
