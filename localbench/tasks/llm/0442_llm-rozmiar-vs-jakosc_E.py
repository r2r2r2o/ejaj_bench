"""llm-rozmiar-vs-jakosc — LLM: rozmiar a jakość na CPU

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.llm_model_review import model_comparison

_T: list[Task] = [
    Task(key="llm-rozmiar-vs-jakosc", domain="llm", difficulty=2, lang="pl", title="LLM: rozmiar a jakość na CPU",
         prompt=("Masz CPU i 16 GB RAM. Porównaj 3B Q8 i 7B Q4, ale nie podano nazw modeli ani "
                 "docelowych zadań. Czy można wskazać jednoznacznego zwycięzcę? Wyjaśnij kompromis "
                 "jakości i prędkości oraz jak podjąć decyzję. Odpowiedz w 2–3 zdaniach."),
         max_tokens=400,
         evaluator=model_comparison,
         expect="Bez konkretnych modeli i zadań nie ma uniwersalnego wyboru; jakość i szybkość należy zmierzyć na docelowym CPU.")
]


def fill() -> None:
    register(_T)
