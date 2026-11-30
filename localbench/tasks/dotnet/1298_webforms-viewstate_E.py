# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=webforms-viewstate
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
"""webforms-viewstate — WebForms: ViewState — do czego i kiedy wyłączyć

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-viewstate", domain="webforms", kind="text", level=2,
             tags=["statyczna"],
             title="WebForms: ViewState — do czego i kiedy wyłączyć",
             prompt=("Czym jest ViewState w WebForms, jak jest przenoszony między żądaniami "
                     "i kiedy warto go wyłączyć? Wspomnij o bezpieczeństwie."),
             max_tokens=900,
             evaluator=must_have([
                 [["hidden", "ukryt", "__viewstate", "pole"]],
                 [["base64", "zakodowan", "serializowan"]],
                 [["szyfrowan", "machash", "signed", "podpis", "widoczn"]],
                 [["duz", "rozmiar", "payload", "waga", "zmniejsz", "wylacz"]],
             ]),
             expect="ViewState to zakodowany w base64 stan kontrolek w ukrytym polu `__ViewState` "
                    "wysyłanym do klienta. Można go podpisać (MAC) i zaszyfrować; wyłącza się go dla "
                    "dużych gridów (rozmiar strony) i wszędzie tam, gdzie dane nie mogą wyciec do klienta.",
             solution="ViewState to serializowany stan kontrolek w ukrytym polu __ViewState, "
                      "kodowany base64 i podpisywany (MAC), opcjonalnie szyfrowany. Wyłączać przy dużych "
                      "gridach (rozmiar, payload) i danych wrażliwych — base64 to nie szyfrowanie.")
]


def fill() -> None:
    register(_T)
