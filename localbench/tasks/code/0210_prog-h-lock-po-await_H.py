# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prog-h-lock-po-await
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=reviewed_answerable
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""prog-h-lock-po-await — Programowanie: blokada a asynchroniczne I/O (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='prog-h-lock-po-await', domain='programowanie', level=4, tags=["edge"],
             title='Programowanie: blokada a asynchroniczne I/O (H)',
             prompt='W kodzie asynchronicznym aktualizacja licznika ginie przy współbieżności, choć użyto blokady. Co jest przyczyną i jaka jest reguła?',
             max_tokens=900,
             evaluator=must_have([
                 ['przez await', 'await oddaje', 'oddaje sterowanie', 'pętli zdarzeń', 'petli zdarzen'],
                 ['między', 'miedzy', 'w środku', 'okno'],
                 ['sekcja krytyczna', 'sekcji krytycznej', 'critical section'],
                 ['zwalniana natychmiast', 'bez operacji wejścia', 'bez operacji wejscia', 'poza nią', 'poza nia'],
             ]),
             solution='PRZYCZYNA: blokada jest trzymana PRZEZ await. W kodzie asynchronicznym await oddaje sterowanie pętli zdarzeń, więc inne zadanie może wejść w ten sam fragment i zobaczyć nieaktualny stan — blokada nie chroni przed przeplotem, bo w czasie oczekiwania na I/O proces wykonuje inny kod. Licznik (odczyt–modyfikacja–zapis) przestaje być ATOMOWY: dwa zadania czytają tę samą wartość, obie dodają jeden, jedna zmiana ginie. REGUŁA: sekcja krytyczna musi być KRÓTKA i bez operacji wejścia–wyjścia — trzymaj blokadę wyłącznie wokół modyfikacji stanu (odczyt, dodanie, zapis), a operacje sieciowe i zapisy do bazy wykonuj POZA nią. Lepiej: nie współdziel stanu między zadaniami (niezależne akumulatory, a potem redukcja).',
             expect='Blokada trzymana przez await — pętla zdarzeń wykonuje wtedy inny kod. Sekcja krytyczna bez I/O, zwalniana natychmiast po zmianie stanu.')
]


def fill() -> None:
    register(_T)
