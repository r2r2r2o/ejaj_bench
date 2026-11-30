# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=webforms-cykl-zycia
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""webforms-cykl-zycia — WebForms: cykl życia strony

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-cykl-zycia", domain="webforms", kind="text", level=2,
             tags=["statyczna"],
             title="WebForms: cykl życia strony",
             prompt=("Wymień w kolejności główne etapy cyklu życia strony ASP.NET WebForms "
                     "i powiedz, w którym z nich odczytywane są wartości z formularza."),
             max_tokens=400,
             evaluator=must_have([
                 [["preinit"]],
                 [["init"]],
                 [["load"]],
                 [["postback", "prerender"]],
                 [["preload", "load", "postback event", "event"]],
             ]),
             expect="PreInit → Init → InitComplete → PreLoad → Load → (control events) → "
                    "LoadComplete → PreRender → SaveState → Render → Unload. Wartości z formularza "
                    "są już dostępne w Load i później (wczytane podczas LoadPostData/ProcessPostData "
                    "po Init).",
             solution="Kolejność: PreInit, Init, InitComplete, PreLoad, Load, zdarzenia "
                      "(np. Button.Click), LoadComplete, PreRender, SaveState, Render, Unload. "
                      "Wartości posterunkowe są wczytywane po Init (LoadPostData) i dostępne od Load.")
]


def fill() -> None:
    register(_T)
