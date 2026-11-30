# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-v-trzy-drzewa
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""git-v-trzy-drzewa — Git: trzy obszary i co robi reset

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="git-v-trzy-drzewa", domain="git", level=5,
             title="Git: trzy obszary i co robi reset",
             prompt=(
                 "Opisz, czym różnią się trzy miejsca, w których może znajdować się zmiana, i jak "
                 "poszczególne warianty cofania wpływają na każde z nich."
             ),
             max_tokens=700,
             evaluator=reject_specific_claim(must_have([
                 ["katalog robocz", "working tree", "pliki na dysku"],
                 ["indeks", "staging", "przygotowan"],
                 ["head", "ostatni commit", "wskaźnik gałęzi"],
                 ["soft", "miękk"],
                 ["mixed", "domyśln"],
                 ["hard", "nieodwracaln", "kasuje zmiany"],
             ]), [
                 r'\bsoft\b[^.\n]{0,80}\b(?:nadpisuj|czysci|usuwa|kasuje)\w*[^.\n]{0,50}\b(?:indeks|katalog|pliki)',
                 r'\bmixed\b[^.\n]{0,80}\b(?:zmienia|przestawia)\s+tylko\s+head',
                 r'\bhard\b[^.\n]{0,80}\b(?:pozostawia|zachowuje)\w*[^.\n]{0,50}\bbez\s+zmian',
             ]),
             solution=(
                 "Trzy obszary to KATALOG ROBOCZY (pliki na dysku), INDEKS (staging, czyli "
                 "przygotowane do commita) i HEAD (wskaźnik gałęzi na ostatni commit). `reset "
                 "--soft` przestawia tylko HEAD — zmiany zostają w indeksie i w plikach. `reset "
                 "--mixed` (DOMYŚLNY) przestawia HEAD i czyści indeks, ale pliki zostają. `reset "
                 "--hard` przestawia HEAD, czyści indeks ORAZ nadpisuje pliki, więc jest "
                 "NIEODWRACALNY dla niezacommitowanej pracy. Zmiana, która nie weszła do indeksu, "
                 "przeżyje `--soft` i `--mixed`, a nie przeżyje `--hard`."
             ),
             expect="Katalog roboczy (working tree) / indeks (staging) / HEAD; soft przesuwa tylko HEAD, mixed przesuwa HEAD i indeks (domyślnie), hard kasuje zmiany (nieodwracalnie).")
]


def fill() -> None:
    register(_T)
