"""llm-u-zapominanie-katastrofalne — LLM: utrata umiejętności po dostrojeniu

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="llm-u-zapominanie-katastrofalne", domain="llm", difficulty=5,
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
             expect="Catastrophic forgetting; LoRA, replay, mały LR, test regresji.")
]


def fill() -> None:
    register(_T)
