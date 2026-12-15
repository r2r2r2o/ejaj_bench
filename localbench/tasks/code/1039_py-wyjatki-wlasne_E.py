# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=py-wyjatki-wlasne
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_python_dane
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""py-wyjatki-wlasne — Python: własny wyjątek

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="py-wyjatki-wlasne", domain="python", kind="code", level=2,
             title="Python: własny wyjątek",
             prompt=("Zdefiniuj wyjątek `ZaMalo(ValueError)` i funkcję `sprawdz(x)`, która rzuca go, "
                     "gdy x < 10, a dla x >= 10 zwraca `'ok'`. Zwróć kod w ```python."),
             max_tokens=400,
             test_code='''assert sprawdz(10) == 'ok'
assert sprawdz(99) == 'ok'
try:
    sprawdz(3)
except ZaMalo:
    pass
else:
    raise AssertionError("nie podniesiono wyjątku")
assert issubclass(ZaMalo, ValueError)
# karta 222: granica x < 10 także tuż pod progiem, dla ujemnych i niecałkowitych
for mala in (9, 9.5, -3):
    try:
        sprawdz(mala)
    except ZaMalo:
        pass
    else:
        raise AssertionError(f"nie podniesiono wyjątku dla {mala}")
assert sprawdz(10.5) == 'ok'
print("PASS")''',
             solution='''class ZaMalo(ValueError):
    pass


def sprawdz(x):
    if x < 10:
        raise ZaMalo(f"za malo: {x}")
    return "ok"''',
             expect='''class ZaMalo(ValueError):
    pass


def sprawdz(x):
    if x < 10:
        raise ZaMalo(f"za malo: {x}")
    return "ok"''',)
]


def fill() -> None:
    register(_T)
