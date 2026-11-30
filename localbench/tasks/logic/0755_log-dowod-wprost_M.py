# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=log-dowod-wprost
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""log-dowod-wprost — Logika: dowód nie wprost

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="log-dowod-wprost", domain="logika", level=3, lang="pl",
         title="Logika: dowód nie wprost",
         prompt=("Udowodnij nie wprost, że jeśli n² jest liczbą parzystą, to n jest parzyste. "
                 "Podaj 3 kroki: założenie przeciwne, sprzeczność, wniosek."),
         max_tokens=700,
         evaluator=kw([("założenie", ["n nieparzyst", "n jest nieparzyst", "n = 2k+1", "n=2k+1", "przypuś",
                                      "przypus"]),
                       ("kwadrat nieparzysty", ["nieparzyst", "parzyst"]),
                       ("sprzeczność", ["sprzeczno", "sprzeczn", "sprzecz"]),
                       ("wniosek", ["zatem", "więc", "wiec", "co kończy", "co konczy", "sprzeczność dowodzi"])]),
         expect="Przypuśćmy, że n jest nieparzyste: n = 2k+1, wtedy n² = 4k²+4k+1 jest nieparzyste — "
                "sprzeczność z założeniem, że n² jest parzyste. Zatem n jest parzyste.")
]


def fill() -> None:
    register(_T)
