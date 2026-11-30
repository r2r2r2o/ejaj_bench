# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ps-v-cudzyslowy-rozszerzanie
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""ps-v-cudzyslowy-rozszerzanie — PowerShell: tekst z podstawieniem raz się rozwija, raz nie

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ps-v-cudzyslowy-rozszerzanie", domain="powershell", level=5,
             tags=["statyczna"],
             title="PowerShell: tekst z podstawieniem raz się rozwija, raz nie",
             prompt=(
                 "Ten sam napis z podstawieniem zmiennej daje różne wyniki w dwóch miejscach "
                 "skryptu. Wyjaśnij regułę i jak budować teksty bezpiecznie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["pojedyncz", "apostrof", "nie podstawia", "dosłown", "doslown", "literaln", "bez rozwijania"],
                 ["podwójn", "podwojn", "podstawia", "rozwija", "interpolacj", "podmienia"],
                 ["nawias", "nawias klamrow", "granic", "granice nazwy", "dwukropek", "ogranicz"],
                 ["format", "operator", "składni", "skladni", "unikaj", "nie buduj", "łączen", "laczen"],
             ]),
             solution=("Pojedyncze cudzysłowy są dosłowne, podwójne rozwijają zmienne. "
                       "Nawiasy klamrowe wyznaczają granice nazwy: ${name}: ; "
                       "dostęp do właściwości w tekście wymaga podwyrażenia $($object.Property), "
                       "a nie ${object.Property}. Operator formatu -f też pozwala budować tekst. "
                       "Dane przekazuj jako parametry zamiast tworzyć tekst polecenia."),
             expect="""Pojedyncze cudzysłowy są dosłowne, podwójne interpolują. ${name}: wyznacza granice nazwy; $($object.Property) oblicza właściwość. Można użyć -f i parametrów.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: format, operator, składni, skladni, unikaj, nie buduj, łączen, laczen.""")
]


def fill() -> None:
    register(_T)
