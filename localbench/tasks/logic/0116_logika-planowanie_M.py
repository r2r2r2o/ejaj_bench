# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logika-planowanie
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""logika-planowanie — Nawodnienie wiader (planowanie)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _eval_jugs(text: str) -> tuple[float, str]:
    """Symulacja sekwencji na dwóch wiadrach; przelew do pełna/wyczerpania."""
    import re
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or "").lower()).replace("→", "->")
    ops = []
    for line in body.splitlines():
        m = re.search(r"\b(napelnij|wylej|przelej)\s*\(\s*([35])(?:\s*(?:->|=>)\s*([35]))?\s*\)", line)
        if not m:
            continue
        op, first, second = m.groups()
        first = int(first)
        second = int(second) if second else None
        if (op == "przelej" and (second is None or first == second)) or (op != "przelej" and second is not None):
            return 0.0, "nieprawidłowe argumenty operacji"
        ops.append((op, first, second, line))
    if not ops:
        return 0.0, "brak poprawnie zapisanych operacji"
    state = {3: 0, 5: 0}
    transfers = 0
    for op, src, dest, line in ops:
        if op == "napelnij":
            state[src] = src
        elif op == "wylej":
            state[src] = 0
        else:
            amount = min(state[src], dest - state[dest])
            state[src] -= amount
            state[dest] += amount
            transfers += 1
        annotation = re.search(r"w wiadrze\s*([35])\s*l\s*zostaj\w*\s*(\d+)\s*l", line)
        if annotation and state[int(annotation.group(1))] != int(annotation.group(2)):
            return 0.0, "błędny opis stanu wiadra"
    if state[5] != 4 and state[3] != 4:
        return 0.0, f"sekwencja kończy się stanem (5 l: {state[5]}, 3 l: {state[3]})"
    if transfers != 3 or len(ops) != 6:
        return 0.6, f"odmierzono 4 l, ale nie minimalną sekwencją: {transfers} przelewy, {len(ops)} operacji"
    return 1.0, "4 l; minimalnie 3 przelewy i 6 operacji"

_T: list[Task] = [
    Task(
        key="logika-planowanie", domain="logika", level=3,
        title="Nawodnienie wiader (planowanie)",
        prompt=(
            "Masz wiadro 5 l i wiadro 3 l oraz nieograniczony kran. Odmierz dokładnie 4 l.\n"
            "Podaj minimalną liczbę kroków i ich sekwencję. Krokiem jest każde `napełnij(X)`, `przelej(X→Y)` "
            "i `wylej(X)`; każdy zapisz w osobnej linii."
        ),
        max_tokens=800,
        evaluator=lambda text, _r=(""): _eval_jugs(text),
        expect=("Minimum: 6 kroków.\nnapełnij(5)\nprzelej(5→3)\nwylej(3)\nprzelej(5→3) — w wiadrze 3 l zostają 2 l\n"
                "napełnij(5)\nprzelej(5→3) — w wiadrze 5 l zostaje 4 l"),
    )
]


def fill() -> None:
    register(_T)
