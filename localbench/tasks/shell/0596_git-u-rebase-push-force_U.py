# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-u-rebase-push-force
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""git-u-rebase-push-force — Git: rebase na gałęzi współdzielonej (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key='git-u-rebase-push-force', domain='git',
             level=6,
             tags=[],
             title='Git: rebase na gałęzi współdzielonej (U)',
             prompt='Po rebase’ie własnej gałęzi wypchnięcie wymaga wymuszenia, a po nim współpracownik traci swoje commity. Co dokładnie się stało i czym różnią się warianty wymuszenia?',
             max_tokens=1100,
             evaluator=reject_specific_claim(must_have([
                 ['histori', 'histor'],
                 ['hasz', 'hash', 'skrót', 'skrot', 'identyfikator'],
                 ['force-with-lease', 'force with lease'],
                 ['nadpis', 'nadpisu', 'nadpisuj', 'wymusz'],
             ]), [r'(?<!nie )\btraci je przy kolejnym pobraniu']),
             solution='Rebase przepisuje commity, więc zmieniają się ich HASZE — historia jest inna niż na serwerze, a push jest odrzucany jako nie-szybkie-przewijanie. Wymuszenie NADPISUJE zdalną gałąź nową historią, więc commity, których nie ma w nowej wersji, znikają z niej — zwykły fetch aktualizuje zdalne referencje śledzące, ale nie usuwa commitów z zachowanej lokalnej gałęzi współpracownika. Odtwarzanie z refloga może być potrzebne, jeśli jego własna referencja została nadpisana lub utracona. Warianty: `--force` nadpisuje bezwarunkowo (niebezpieczne), a `--force-with-lease` sprawdza, czy zdalna gałąź jest w stanie, jakiego się spodziewamy — i odmawia, jeśli ktoś zdążył coś dopchnąć. Na gałęzi WSPÓŁDZIELONEJ unikaj przepisywania historii bez uzgodnienia; po uzgodnionym rebase każdy współpracownik musi świadomie pogodzić lokalną historię.', expect="""Rebase przepisuje commity, więc zmieniają się ich HASZE — historia jest inna niż na serwerze, a push jest odrzucany jako nie-szybkie-przewijanie. Wymuszenie NADPISUJE zdalną gałąź nową historią, więc commity, których nie ma w nowej wersji, znikają z niej — zwykły fetch aktualizuje zdalne referencje śledzące, ale nie usuwa commitów z zachowanej lokalnej gałęzi współpracownika. Odtwarzanie z refloga może być potrzebne, jeśli jego własna referencja została nadpisana lub utracona. Warianty: `--force` nadpisuje bezwarunkowo (niebezpieczne), a `--force-with-lease` sprawdza, czy zdalna gałąź jest w stanie, jakiego się spodziewamy — i odmawia, jeśli ktoś zdążył coś dopchnąć. Na gałęzi WSPÓŁDZIELONEJ unikaj przepisywania historii bez uzgodnienia; po uzgodnionym rebase każdy współpracownik musi świadomie pogodzić lokalną historię.""")
]


def fill() -> None:
    register(_T)
