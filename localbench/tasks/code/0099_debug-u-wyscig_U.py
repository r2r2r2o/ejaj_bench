# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=debug-u-wyscig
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
"""debug-u-wyscig — Debug: wyścig, który znika w debuggerze (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
import threading

_T: list[Task] = [
    Task(key="debug-u-wyscig", domain="debug", level=6, tags=["statyczna"],
             title="Debug: wyścig, który znika w debuggerze (ultra hard)",
             prompt=(
                 'Dwa wątki w Pythonie zwiększają wspólny licznik przez `counter += 1` bez blokady i czasem gubią '
                 'aktualizacje. Po ustawieniu punktu przerwania w pętli wynik jest zawsze poprawny.\na) Dlaczego '
                 'punkt przerwania ukrywa błąd i czy poprawny wynik pod debuggerem dowodzi, że kod jest poprawny?\n'
                 'b) Czy `+=` na liczbie całkowitej jest w Pythonie operacją atomową? Uzasadnij.\nc) Podaj sposób '
                 'potwierdzenia wyścigu bez zatrzymywania programu w debuggerze.'
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["odczyt", "read", "wczyt", "kopiuj"],
                 ["zapis", "write", "zapisz", "przypis"],
                 ["gil", "global interpreter lock", "przeplot", "kontekst"],
                 ["lock", "zamek", "mutex", "semaphore"],
                 ["kolejk", "queue", "atomow", "threading"],
                 ["wolniejsz", "synchroniz", "przestaje", "zmienia timing", "timing"],
             ]),
             solution=(
                 'a) Zatrzymanie w punkcie przerwania zmienia moment przełączania wątków: wykonują się prawie po '
                 'kolei, więc przeplot prawie nie zachodzi. Poprawny wynik niczego nie dowodzi, bo wyścig nadal '
                 'jest w kodzie: breakpoint nie jest synchronizacją.\nb) Nie ma takiej gwarancji. `+=` to osobno '
                 'odczyt, dodawanie i zapis, a przełączenie wątku może nastąpić między nimi; GIL chroni '
                 'interpreter, nie całą tę sekwencję.\nc) Uruchomić program wiele razy z większą liczbą wątków i '
                 'małym `sys.setswitchinterval`, i porównać licznik z oczekiwaną sumą. Drugi test z '
                 '`threading.Lock` powinien zawsze dać pełny wynik.'
             ),
             expect="Breakpoint zmienia timing i ukrywa przeplot; += nie jest atomowe (odczyt, dodanie, zapis); test wielokrotny z małym switchinterval.")
]


def fill() -> None:
    register(_T)
