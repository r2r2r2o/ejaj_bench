# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-rejestr
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""pl-rejestr — Zmiana rejestru wypowiedzi

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import contains_all, Task, register

def _eval_official(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    formal = any(k in body for k in ("państwo", "państwa", "uprzejmie", "proszę", "prosze", "zwracam się", "zwracam sie", "szanowni"))
    slang = [k for k in ("ogarn", "ej,", "spoko", "luz", "czemu") if k in body]
    polite_all = contains_all(["faktur"])(text)[0]
    # PUŁAPKA: samo PRZEPISANIE treści zadania zawiera „Państwo" (w nawiasie)
    # i „faktura", więc dawało 0,70 — powyżej progu. Wymagamy ŚLADU PRZEKSZTAŁCENIA:
    # zwrotu grzecznościowego, którego w treści zadania nie ma.
    #
    # („proszę" i „zwracam się" są w treści zadania — jako przykłady — więc NIE mogą
    # być dowodem; zostają tylko zwroty, których prompt nie zawiera.)
    przeksztalcenie = any(k in body for k in ("uprzejmie", "szanowni", "z poważaniem",
                                              "będę wdzięczny", "bede wdzieczny",
                                              "prosimy o", "proszę o pilne", "prosze o pilne",
                                              "z góry", "z gory"))
    # waga przekształcenia podniesiona: bez niego to nie jest wykonane zadanie,
    # a samo „Państwo" i „faktura" są w treści (0,45 + 0,10 = 0,55 < 2/3)
    # Brak slangu NIE jest osiągnięciem — „Nie wiem." go nie zawiera i dostawało 0,15
    # za nic. Waga slangu przeszła na formalność i przekształcenie. Dodatkowo bez treści
    # zadania (słowo o fakturze) nie ma czego przekształcać, więc wynik jest zerowany.
    if not polite_all:
        return 0.0, f"brak treści zadania (słowo o fakturze): {text.strip()[:60]!r}"
    score = 0.35 * formal + 0.10 * polite_all + 0.55 * przeksztalcenie
    return score, (f"oficjalny={formal}, slang={slang or 'brak'}, "
                   f"sens zachowany={polite_all > 0}, przeksztalcenie={przeksztalcenie}")

_T: list[Task] = [
    Task(
        key="pl-rejestr", domain="polski", level=3,
        title="Zmiana rejestru wypowiedzi",
        prompt=(
            "Przekształć zdanie na formę oficjalną (email do klienta, forma 'Państwo'), zachowując sens:\n"
            "`Ej, nie ogarniam czemu faktura znowu nie przyszła, ogarnijcie to szybko.`"
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _eval_official(text),
        expect="Szanowni Państwo, uprzejmie proszę o pilne rozwiązanie sprawy faktury, która znowu nie dotarła. Z poważaniem",
    )
]


def fill() -> None:
    register(_T)
