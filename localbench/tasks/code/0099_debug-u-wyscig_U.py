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
                 "W pewnym środowisku licznik w dwóch wątkach: `counter += 1` w pętli 100 000 razy daje "
                 "wynik mniejszy niż 200 000. Po dodaniu breakpointa wynik jest poprawny.\n"
                 "a) Dlaczego wynik jest za mały — podaj mechanizm na poziomie instrukcji?\n"
                 "b) Dlaczego breakpoint „naprawia” błąd?\n"
                 "c) Podaj dwie poprawki w Pythonie.\n"
                 "d) Czy Python gwarantuje atomowość `+=` na int?"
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
                 "Jeśli wystąpi PRZEPLOT między ODCZYTEM i ZAPISEM, dwa wątki mogą "
                 "odczytać tę samą wartość, a jedna aktualizacja zostanie utracona. "
                 "Breakpoint zmienia TIMING i może ukryć błąd, ale nie jest synchronizacją. "
                 "Użyj threading.Lock wokół całej operacji albo queue.Queue do pojedynczego "
                 "właściciela stanu. Python nie gwarantuje ogólnie atomowości +=; "
                 "zachowanie GIL i miejsca przełączeń zależą od implementacji, wersji "
                 "i instrumentacji, nie od samej liczby instrukcji bajtowych."
             ),
             expect="Możliwy przeplot read-modify-write; breakpoint zmienia timing; Lock albo kolejka.")
]


def fill() -> None:
    register(_T)
