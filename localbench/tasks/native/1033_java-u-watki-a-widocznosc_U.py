# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=java-u-watki-a-widocznosc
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""java-u-watki-a-widocznosc — Java: zmiana pola nie jest widoczna w innym wątku (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='java-u-watki-a-widocznosc', domain='java',
             level=6,
             tags=[],
             title='Java: zmiana pola nie jest widoczna w innym wątku (U)',
             prompt='Wątek ustawia zmienną logiczną i oczekuje, że drugi wątek zakończy pracę. Drugi wątek kręci się dalej, choć wartość została ustawiona. Czy to błąd kompilatora i co to naprawia?',
             max_tokens=1100,
             evaluator=must_have([
                 ['widocznoś', 'widocznos', 'volatile', 'pamięci podręcznej', 'pamieci podrecznej'],
                 ['barier', 'ogrodzenie', 'happens-before', 'wolatile', 'błyskawic'],
                 ['atomow', 'atomic', 'synchroniz', 'lock'],
                 ['pamięć', 'pamiec', 'cache', 'rejestr', 'optymalizacj'],
             ]),
             solution='To nie jest błąd kompilatora, tylko skutek MODELU PAMIĘCI: wątki mogą trzymać wartość w PAMIĘCI PODRĘCZNEJ albo w REJESTRZE, a kompilator może zmienną w pętli potraktować jako niezmienną i „zoptymalizować” jej odczyt z pętli. Dlatego drugi wątek nie WIDZI zmiany. Naprawa najprostsza: oznaczyć pole jako VOLATILE, co wymusza odczyt z pamięci głównej i ustanawia relację HAPPENS-BEFORE przy zapisie i odczycie. Alternatywy: użyć klasy ATOMIC (np. AtomicBoolean), która daje tę samą widoczność i operacje niepodzielne, albo SYNCHRONIZACJI (monitor, blokada), która ustanawia tę samą relację i dodatkowo zapewnia wzajemne wykluczanie. Uwaga: volatile NIE daje atomowości dla złożonych operacji (i++); do liczników trzeba atomic albo blokady. Warto też nie „kręcić się” w pętli — użyć mechanizmu oczekiwania (kolejka, latch).', expect="""To nie jest błąd kompilatora, tylko skutek MODELU PAMIĘCI: wątki mogą trzymać wartość w PAMIĘCI PODRĘCZNEJ albo w REJESTRZE, a kompilator może zmienną w pętli potraktować jako niezmienną i „zoptymalizować” jej odczyt z pętli. Dlatego drugi wątek nie WIDZI zmiany. Naprawa najprostsza: oznaczyć pole jako VOLATILE, co wymusza odczyt z pamięci głównej i ustanawia relację HAPPENS-BEFORE przy zapisie i odczycie. Alternatywy: użyć klasy ATOMIC (np. AtomicBoolean), która daje tę samą widoczność i operacje niepodzielne, albo SYNCHRONIZACJI (monitor, blokada), która ustanawia tę samą relację i dodatkowo zapewnia wzajemne wykluczanie. Uwaga: volatile NIE daje atomowości dla złożonych operacji (i++); do liczników trzeba atomic albo blokady. Warto też nie „kręcić się” w pętli — użyć mechanizmu oczekiwania (kolejka, latch).""")
]


def fill() -> None:
    register(_T)
