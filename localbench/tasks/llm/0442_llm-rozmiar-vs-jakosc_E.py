# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-rozmiar-vs-jakosc
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""llm-rozmiar-vs-jakosc — LLM: rozmiar a jakość na CPU

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.llm_model_review import model_comparison

_T: list[Task] = [
    Task(key="llm-rozmiar-vs-jakosc", domain="llm", level=2, lang="pl", title="LLM: rozmiar a jakość na CPU",
         prompt=("Masz CPU i 16 GB RAM. Porównaj 3B Q8 i 7B Q4, ale nie podano nazw modeli ani "
                 "docelowych zadań. Czy można wskazać jednoznacznego zwycięzcę? Wyjaśnij kompromis "
                 "jakości i prędkości oraz jak podjąć decyzję. Odpowiedz w 2–3 zdaniach."),
         max_tokens=400,
         evaluator=model_comparison,
         expect="Między 3B Q8 a 7B Q4 nie ma uniwersalnego wyboru — brak danych bez konkretnych modeli i zadań; jakość i szybkość trzeba zmierzyć na docelowym CPU.")
]


def fill() -> None:
    register(_T)
