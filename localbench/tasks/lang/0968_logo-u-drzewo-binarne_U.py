# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logo-u-drzewo-binarne
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""logo-u-drzewo-binarne — Logo: drzewo binarne z powrotem do rozgałęzienia

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="logo-u-drzewo-binarne", domain="logo", level=6,
             title="Logo: drzewo binarne z powrotem do rozgałęzienia",
             prompt=(
                 "Napisz procedurę rysującą drzewo binarne o zadanej głębokości: pień, dwa "
                 "odgałęzienia pod kątem, rekurencja i powrót do punktu rozgałęzienia po każdej "
                 "gałęzi (każde wywołanie nie-bazowe wraca do punktu, z którego ruszyło). "
                 "Zwróć kod w ```logo."
             ),
             max_tokens=750,
             # F0455: cofnięcia rodzica po dzieciach łamały niezmiennik (przy n = 1
             # dzieci nic nie rysują, a rodzic i tak się cofał w bok). Poprawnie:
             # każde dziecko wraca samo, rodzic cofa tylko własny pień.
             # Skalowane cofnięcie (o długość gałęzi, nie pnia) to błędna teza.
             evaluator=reject_specific_claim(must_have([
                 ["to drzewo"],
                 ["if :n > 0", "if", "warun", "gdy :n", "dla :n = 0 nic"],
                 ["drzewo :n - 1", "drzewo :n-1", "rekurenc"],
                 ["bk :d", "bk", "back", "cofnij", "powrót", "powrot", "wraca"],
                 ["lt 30", "left", "lewo"],
                 ["rt 60", "right", "prawo", "60"],
             ]), [r"pu\s+bk\s+:d\s*\*", r"bk\s+:d\s*\*"]),
             solution=(
                 "to drzewo :n :d\n"
                 "  if :n > 0 [\n"
                 "    fd :d\n"
                 "    lt 30\n"
                 "    drzewo :n - 1 :d * 0.7\n"
                 "    rt 60\n"
                 "    drzewo :n - 1 :d * 0.7\n"
                 "    lt 30\n"
                 "    bk :d\n"
                 "  ]\n"
                 "end\n\n"
                 "drzewo 4 60"
             ),
             expect="""Rekurencja z warunkiem, dzieci wracają same, rodzic cofa pień bk :d, lt 30 / rt 60.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: to drzewo.""")
]


def fill() -> None:
    register(_T)
