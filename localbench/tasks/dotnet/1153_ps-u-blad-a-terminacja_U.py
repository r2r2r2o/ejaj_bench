# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ps-u-blad-a-terminacja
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""ps-u-blad-a-terminacja — PowerShell: polecenie nie zatrzymuje skryptu (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='ps-u-blad-a-terminacja', domain='powershell',
             level=6,
             tags=['statyczna'],
             title='PowerShell: polecenie nie zatrzymuje skryptu (U)',
             prompt='Skrypt ma kończyć się na błędzie, ale mimo błędu leci dalej. Co decyduje o tym, czy błąd jest kończący, i jak wymusić zatrzymanie?',
             max_tokens=1100,
             evaluator=must_have([
                 ['erroraction', 'erroractionpreference', 'silentlycontinue', 'stop'],
                 ['kończąc', 'konczac', 'terminat', 'nie kończ', 'nie koncz'],
                 ['try', 'catch', 'throw'],
                 ['kod', 'exit', 'wynik'],
             ]),
             solution='PowerShell rozróżnia błędy kończące i niekończące. Dla błędów PowerShell ustaw -ErrorAction Stop lub $ErrorActionPreference = "Stop"; try/catch pozwala je obsłużyć, a throw ponownie zgłosić. Nieobsłużony błąd kończący skrypt w nowym procesie pwsh -File lub -Command normalnie daje kod wyjścia 1. Jeśli błąd złapano lub ukryto, należy samemu określić kod exit i propagację. Programy natywne mają własne kody ($LASTEXITCODE), które trzeba osobno sprawdzać; lokalny parametr może nadpisać preferencję.', expect="""PowerShell rozróżnia błędy kończące i niekończące. Dla błędów PowerShell ustaw -ErrorAction Stop lub $ErrorActionPreference = "Stop"; try/catch pozwala je obsłużyć, a throw ponownie zgłosić. Nieobsłużony błąd kończący skrypt w nowym procesie pwsh -File lub -Command normalnie daje kod wyjścia 1. Jeśli błąd złapano lub ukryto, należy samemu określić kod exit i propagację. Programy natywne mają własne kody ($LASTEXITCODE), które trzeba osobno sprawdzać; lokalny parametr może nadpisać preferencję.""")
]


def fill() -> None:
    register(_T)
