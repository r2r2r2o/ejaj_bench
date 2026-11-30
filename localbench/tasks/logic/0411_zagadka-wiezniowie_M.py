# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=zagadka-wiezniowie
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=reviewed_answerable
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""zagadka-wiezniowie — Zagadka: kolor kapelusza

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _eval_hats(text: str) -> tuple[float, str]:
    from localbench.static_eval import must_have
    conclusion = ["nie da się ustalić", "nie da sie ustalic", "nie zawsze", "nie można ustalić", "nie mozna ustalic", "nie da się jednoznacznie"]
    if not any(x in (text or "").lower() for x in conclusion):
        return 0.0, "brak wniosku o niejednoznaczności"
    return must_have([conclusion, ["biały", "bialy", "białe", "biale"],
                      ["czarny", "czarne", "czarnych"]])(text)

_T: list[Task] = [
    Task(
        key="zagadka-wiezniowie", domain="logika", level=3, lang="pl", tags=["zagadka"],
        title="Zagadka: kolor kapelusza",
        prompt=(
            "Trzej więźniowie w rzędzie mają kapelusze: A widzi B i C, B widzi C, C nie widzi nikogo. "
            "Kapelusze są 2 czarne i 3 białe. Po kolei (C pytany pierwszy) każdy mówi, czy zna swój kolor. "
            "C mówi 'nie wiem', B mówi 'nie wiem'. Czy A zawsze może ustalić swój kolor? Wyjaśnij."
        ),
        max_tokens=350,
        evaluator=lambda text, _r=(""): _eval_hats(text),
        expect="A: nie da się ustalić, czy zawsze wygrywa; przy dwóch czarnych kapeluszach A wie, że ma biały.",
    )
]


def fill() -> None:
    register(_T)
