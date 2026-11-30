# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-u-zapominanie-katastrofalne
# verifier_kind=rubric_judge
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
"""llm-u-zapominanie-katastrofalne — LLM: utrata umiejętności po dostrojeniu

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="llm-u-zapominanie-katastrofalne", domain="llm", level=6,
             title="LLM: utrata umiejętności po dostrojeniu",
             prompt=(
                 "Po dostrojeniu modelu na wąskiej domenie przestał radzić sobie z zadaniami "
                 "ogólnymi. Opisz mechanizm i sposoby ograniczenia tego efektu."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["katastroficzn", "catastrophic forgetting", "zapominani"],
                 ["rozkład", "dystrybu", "dryf", "oddalenie"],
                 ["lora", "adapter", "mała liczba parametr"],
                 ["replay", "mieszank", "dane ogólne", "proporcj"],
                 ["learning rate", "tempo uczenia", "lr"],
                 ["regres", "zestaw kontrolny", "ewaluacj"],
             ]),
             solution=(
                 "To katastroficzne zapominanie: dostrajanie przesuwa wagi tak, by minimalizować "
                 "błąd na wąskim ROZKŁADZIE danych, i wagi odpowiedzialne za ogólne umiejętności "
                 "dryfują. Środki: metody niskiego rzędu (LoRA, adaptery), które zmieniają MAŁĄ "
                 "LICZBĘ PARAMETRÓW i mniej ruszają resztę; REPLAY, czyli domieszanie danych "
                 "ogólnych w odpowiedniej PROPORCJI; niski LEARNING RATE i krótkie trenowanie. "
                 "Kontrola: zestaw REGRESYJNY uruchamiany przed i po, bo bez pomiaru nie widać, "
                 "ile umiejętności ubyło."
             ),
             expect="""Catastrophic forgetting; LoRA, replay, mały LR, test regresji.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: rozkład, dystrybu, dryf, oddalenie.""")
]


def fill() -> None:
    register(_T)
