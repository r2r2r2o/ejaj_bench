# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-v-systemd-zaleznosci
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
"""linux-v-systemd-zaleznosci — Linux: zależności i restart usługi systemd

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="linux-v-systemd-zaleznosci", domain="linux", level=5,
             title="Linux: zależności i restart usługi systemd",
             prompt=(
                 "Usługa wstaje przed bazą danych i kończy się błędem. Opisz, jak wymusić poprawną "
                 "kolejność startu i co zrobić, gdy baza padnie już po starcie."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["after", "before"],
                 ["requires", "wants", "binds to"],
                 ["nie gwarantuje", "kolejność", "kolejność startu"],
                 ["restart", "on-failure", "restartsec"],
                 ["ready", "gotowości", "nasłuchuje", "port"],
                 ["execstartpre", "wait", "healthcheck", "sprawdz"],
             ]),
             solution=(
                 "Kolejność startu ustalają `After=` / `Before=`, ale to tylko porządek, a nie "
                 "warunek gotowości — `After=` NIE GWARANTUJE, że usługa obok już przyjmuje "
                 "połączenia. Do twardej zależności służą `Requires=` albo `Wants=` (słabsze) i "
                 "`BindsTo=`. Gdy baza padnie po starcie, ratunkiem jest sekcja `Restart=on-failure` "
                 "z `RestartSec=` i ponawianie. Najpewniejsze rozwiązanie: własny `ExecStartPre` "
                 "czekający na gotowość (nasłuchujący PORT albo healthcheck) i typ jednostki "
                 "odzwierciedlający gotowość."
             ),
             expect="""After=/Requires= to nie gotowość; Restart=on-failure + czekanie na port.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nie gwarantuje, kolejność, kolejność startu, execstartpre, wait, healthcheck, sprawdz.""")
]


def fill() -> None:
    register(_T)
