# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=py-u-asycon-oczekuje-w-petli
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
"""py-u-asycon-oczekuje-w-petli — Python: zadanie, które nigdy nie kończy się w pętli (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
import time

_T: list[Task] = [
    Task(key="py-u-asycon-oczekuje-w-petli", domain="python", level=6, tags=["edge"],
             title="Python: zadanie, które nigdy nie kończy się w pętli (U)",
             prompt=(
                 "Funkcja asynchroniczna pobiera strony w pętli i wykonuje `await`, ale program "
                 "przez cały czas zajmuje jeden rdzeń, a pozostałe zadania nie ruszają. Dodatkowo "
                 "w środku jest `time.sleep(1)` „na wszelki wypadek”. Wyjaśnij oba objawy, "
                 "rozdziel ich przyczyny (co blokuje pętlę, a co obciąża CPU) i nazwij "
                 "dokładnie, co blokuje pętlę zdarzeń."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 # treść zawiera „await", „pętli", „time.sleep" i „zadania" — punkt musi
                 # wymagać MECHANIZMU (jednowątkowość, blokowanie wątku) i POPRAWKI
                 ["jednowątkow", "jednowatkow", "jeden wątek", "jeden watek", "event loop", "pętla zdarzeń", "petla zdarzen"],
                 ["blokuje wątek", "blokuje watek", "zajmuje wątek", "zajmuje watek", "blokuje pętl",
                  "blokuje petl", "zatrzymuje pętl", "zatrzymuje petl"],
                 ["asyncio.sleep", "asyncio . sleep", "odddaje sterowanie", "oddać sterowanie", "oddac sterowanie"],
                 ["to_thread", "run_in_executor", "executor", "wątek roboczy", "watek roboczy",
                  "bibliotek", "synchronicznego"],
                 ["create_task", "gather", "współbieżnie", "wspolbieznie", "równolegle", "rownolegle"],
                 # F0416: sleep(0.2) daje wall 0.2 s przy cpu ~0 — spanie zatrzymuje
                 # pętlę, ale NIE spala CPU; zajęty rdzeń ma osobną przyczynę.
                 ["nie spala", "wątek śpi", "watek spi", "osobną przyczynę",
                  "osobna przyczyne", "osobne źródło", "osobne zrodlo", "nie zawiesza"],
             ]),
             solution=(
                 "PĘTLA ZDARZEŃ (EVENT LOOP) jest jednowątkowa: `AWAIT` ODDAJE STEROWANIE tylko "
                 "wtedy, gdy wywołana funkcja naprawdę czeka asynchronicznie. `TIME.SLEEP` "
                 "BLOKUJE WĄTEK, więc pętla stoi i żadne inne ZADANIE nie może się wykonać — "
                 "to pierwszy objaw: brak postępu. Samo spanie NIE SPALA CPU (wątek śpi) — "
                 "zajęty rdzeń ma OSOBNĄ PRZYCZYNĘ: synchroniczne LICZENIE albo await, który "
                 "NIE ZAWIESZA wykonywania i kręci się bez oddawania sterowania. Innymi słowy "
                 "kod SYNCHRONICZNY (biblioteka bez wersji async, ciężkie liczenie, I/O plikowe) "
                 "wywołany bezpośrednio w korutynie blokuje PĘTLĘ ZDARZEŃ na cały czas trwania. "
                 "Poprawnie: używać `asyncio.sleep`, a kod blokujący wypchnąć do wątku przez "
                 "`asyncio.to_thread` albo `run_in_executor`; zadania uruchamiać przez "
                 "`create_task`/`gather`, żeby biegły WSPÓŁBIEŻNIE. Diagnostyka: włącz tryb "
                 "debug pętli — zgłasza wywołania zwrotne trwające dłużej niż próg."
             ),
             expect="""time.sleep blokuje jednowątkową pętlę zdarzeń; await nie pomoże przy kodzie synchronicznym; asyncio.sleep, to_thread/executor, gather.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: blokuje wątek, blokuje watek, zajmuje wątek, zajmuje watek, blokuje pętl, blokuje petl, zatrzymuje pętl, zatrzymuje petl, nie spala, wątek śpi, watek spi, osobną przyczynę, osobna przyczyne, osobne źródło, osobne zrodlo, nie zawiesza.""")
]


def fill() -> None:
    register(_T)
