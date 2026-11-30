# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=py-v-gil-i-watki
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
"""py-v-gil-i-watki — Python: wątki nie przyspieszają liczenia (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="py-v-gil-i-watki", domain="python", level=5,
             tags=["edge"],
             title="Python: wątki nie przyspieszają liczenia (V)",
             prompt=(
                 "Program liczy sumy w pętli w czterech wątkach (CPython ze standardowym "
                 "GIL-em) i działa tak samo szybko jak w jednym. Wyjaśnij, dlaczego, jaka "
                 "blokada za to odpowiada, i kiedy wątki w Pythonie naprawdę pomagają."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["gil", "global interpreter lock", "globalnej blokad"],
                 ["wątk", "watk", "współbieżn", "wspolbiezn"],
                 ["i/o", "io", "wejścia", "wejscia", "sieci", "dysku", "czekan", "blokując", "blokujac"],
                 ["proces", "multiprocessing", "wieloprocesow"],
                 # F0415: diagnoza dotyczy CPython ze standardowym GIL-em, nie
                 # buildów free-threaded (od 3.13) — zakres trzeba nazwać.
                 # Dług-09: „ze standardowym" jest w prompcie (wyciek 0.6) —
                 # grupa wymaga nazwania alternatywy/wersji, nie echa promptu.
                 ["free-threaded", "free threaded", "bez gila", "no-gil", "nogil",
                  "3.13", "3.14", "od wersji 3", "buildzie free", "buildzie bez"],
             ]),
             solution=(
                 "W CPythonie ze standardowym GIL-em (GLOBAL INTERPRETER LOCK) — czyli nie w "
                 "buildzie free-threaded dostępnym od wersji 3.13 — w danej chwili tylko jeden "
                 "WĄTEK wykonuje kod Pythona, więc cztery wątki liczące w pętli nie robią nic "
                 "równolegle — dzielą jedną blokadę i suma czasu jest ta sama. Wątki pomagają "
                 "przy operacjach WEJŚCIA/WYJŚCIA (I/O): sieć, dysk, czekanie na odpowiedź — GIL "
                 "jest wtedy zwalniany i inne wątki mogą pracować. Do prawdziwego równoległego "
                 "liczenia używa się PROCESÓW (`multiprocessing`), bo każdy ma własny interpreter "
                 "i własny GIL, albo bibliotek, które zwalniają GIL (NumPy)."
             ),
             expect="""GIL dopuszcza jeden wątek naraz przy liczeniu; wątki pomagają przy I/O; do równoległości użyć procesów (multiprocessing).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: free-threaded, free threaded, bez gila, no-gil, nogil, 3.13, 3.14, od wersji 3, buildzie free, buildzie bez.""")
]


def fill() -> None:
    register(_T)
