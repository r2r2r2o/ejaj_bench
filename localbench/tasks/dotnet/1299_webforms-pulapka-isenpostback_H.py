# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=webforms-pulapka-isenpostback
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
"""webforms-pulapka-isenpostback — WebForms: pułapka IsPostBack w Page_Load

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-pulapka-isenpostback", domain="webforms", kind="text", level=4,
             tags=["statyczna", "edge"],
             title="WebForms: pułapka IsPostBack w Page_Load",
             prompt=("W aplikacji ASP.NET Web Forms programista wypełnia listę rozwijaną na stronie w każdym odświeżeniu "
                     "strony, bez rozróżnienia pierwszego wejścia od odpowiedzi zwrotnej. Co się "
                     "stanie z wyborem użytkownika i jak to naprawić? Nazwij właściwość strony, "
                     "której należy użyć w warunku."),
             max_tokens=900,
             evaluator=must_have([
                 [["nadpis", "nadpisuj", "reset", "przywrac", "gub", "zeruje", "kasuje"]],
                 [["ispostback", "!ispostback", "if (!isp"]],
                 [["viewstate", "stan", "odtworz", "selectedvalue"]],
             ]),
             expect="""Przy każdym postbacku lista jest ponownie wypełniana, więc wybór użytkownika zostaje nadpisany/resetowany. Naprawa: wypełniać tylko gdy `!IsPostBack`.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: viewstate, stan, odtworz, selectedvalue.""",
             solution="Wybór zostanie nadpisany — lista jest odtwarzana przy każdym postbacku i traci "
                      "SelectedValue. Poprawka: `if (!IsPostBack) { /* wypełnij listę */ }`.")
]


def fill() -> None:
    register(_T)
