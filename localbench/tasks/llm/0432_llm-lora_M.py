# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-lora
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""llm-lora — LLM: LoRA i QLoRA

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-lora", domain="llm", level=3, lang="pl", title="LLM: LoRA i QLoRA",
         prompt=("Czym jest LoRA i czym różni się od pełnego fine-tuningu? Co dodatkowo robi QLoRA? "
                 "Podaj dwie liczby: typowy rangi `r` i redukcję liczby trenowanych parametrów."),
         max_tokens=500,
         evaluator=kw([("niskorzędowe", ["niskorzęd", "niskorzed", "low-rank", "rangi", "ranga", "A i B", "AB"]),
                       ("zamrożone wagi", ["zamraż", "zamraz", "nie zmienia", "freeze", "bazow"]),
                       ("qlora kwantyzuje", ["4 bit", "4-bit", "kwantyz", "nf4", "quantiz"]),
                       ("ranga", ["8", "16", "32", "r=8", "r=16"]),
                       ("redukcja", ["1%", "0.1%", "0,1%", "mniej niż", "mniej niz", "procent"])]),
         expect="LoRA dodaje niskorzędowe macierze A i B do wybranych warstw i trenuje tylko je, zostawiając "
                "bazowe wagi zamrożone. QLoRA dodatkowo kwantyzuje bazę do 4 bitów (NF4) i trenuje adaptery "
                "w wyższej precyzji. Typowo r=8..16, trenuje się <1% parametrów.")
]


def fill() -> None:
    register(_T)
