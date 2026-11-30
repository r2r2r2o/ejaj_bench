# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=webforms-v-ajax-odswiezanie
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
"""webforms-v-ajax-odswiezanie — WebForms: częściowe odświeżanie psuje stan strony

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-v-ajax-odswiezanie", domain="webforms", level=5,
             tags=["statyczna"],
             title="WebForms: częściowe odświeżanie psuje stan strony",
             prompt=(
                 "Strona odświeża tylko fragment i po kilku kliknięciach inne części przestają "
                 "reagować albo pokazują stare dane. Wyjaśnij, gdzie powstaje problem i jak "
                 "zaprojektować takie odświeżanie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["częśc", "czesc", "fragment", "obszar", "panel", "region"],
                 ["stan", "widok", "viewstate", "kontekst", "spójn", "spojn"],
                 ["serwer", "pełn", "peln", "cał", "cal", "odtworzen", "cykl", "żądan", "zadan"],
                 ["jaw", "jawn", "zależnośc", "zaleznosc", "kolejnośc", "kolejnosc", "unika", "oddziel"],
             ]),
             solution=(
                 "Odświeżanie CZĘŚCI wysyła żądanie dotyczące jednego OBSZARU, ale serwer i tak "
                 "odtwarza CAŁY cykl strony: jeśli inne fragmenty nie są odtworzone w tym żądaniu "
                 "(bo nie ma ich w drzewie albo są warunkowo pomijane), ich STAN/CZĘŚĆ WIDOKU "
                 "przestaje być spójna — stąd stare dane i martwe kontrolki. Projekt: trzymać "
                 "niezależne fragmenty jako ODDZIELNE, JAWNIE zdefiniowane REGIONY, a KONTROLKI "
                 "odtwarzać w każdym żądaniu w tej samej KOLEJNOŚCI; dane odczytywać z jednego "
                 "źródła, a nie z kopii w kilku miejscach; unikać mieszania pełnego i częściowego "
                 "odświeżania w tym samym obszarze. Wniosek: „częściowe” dotyczy tylko tego, co "
                 "wraca do przeglądarki — cykl serwerowy jest nadal CAŁY, więc STAN trzeba "
                 "projektować JAWNIE, a nie liczyć, że sam się utrzyma."
             ),
             expect="Serwer odtwarza cały cykl, więc odtwarzanie kontrolek i spójność stanu fragmentów trzeba projektować jawnie.")
]


def fill() -> None:
    register(_T)
