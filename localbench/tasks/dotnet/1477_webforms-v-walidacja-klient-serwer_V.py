# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=webforms-v-walidacja-klient-serwer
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
"""webforms-v-walidacja-klient-serwer — WebForms: walidacja w przeglądarce przepuszcza złe dane

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="webforms-v-walidacja-klient-serwer", domain="webforms", level=5,
             tags=["statyczna"],
             title="WebForms: walidacja w przeglądarce przepuszcza złe dane",
             prompt=(
                 "Formularz ma walidację po stronie przeglądarki, a i tak do bazy trafiają "
                 "niepoprawne wartości. Wyjaśnij, gdzie trzeba powtórzyć sprawdzanie i dlaczego "
                 "samo sprawdzenie w przeglądarce nie wystarcza."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["pominięt", "pominiety", "obejśc", "obejsc", "wyłączon", "wylaczon", "ręczn", "reczn", "nie ufa"],
                 ["serwer", "stronie serwera", "po stronie serwera", "po stronie usług"],
                 ["powtórz", "powtorz", "te same reguł", "te same regul", "wspóln", "wspoln", "jedno źródł"],
                 ["bezpieczenstw", "wstrzykn", "wstrzykniec", "uprawnie", "spójnośc", "spojnosc"],
             ]),
             solution=(
                 "Sprawdzenie w PRZEGLĄDARCE jest wyłącznie wygodą dla użytkownika: można je "
                 "WYŁĄCZYĆ, OBEJŚĆ albo wysłać żądanie RĘCZNIE, więc nigdy nie jest "
                 "zabezpieczeniem. Dlatego te same reguły trzeba POWTÓRZYĆ PO STRONIE SERWERA — "
                 "najlepiej w JEDNYM WSPÓLNYM ŹRÓDLE (wspólne reguły używane po obu stronach), "
                 "żeby nie rozjechały się z czasem. Walidacja serwerowa chroni przed niepoprawnymi "
                 "danymi, WSTRZYKNIĘCIEM treści, obejściem UPRAWNIEŃ i utratą SPÓJNOŚCI, a także "
                 "służy jako miejsce komunikatów błędów. Wniosek: przeglądarka filtruje, serwer "
                 "decyduje — jeśli reguła istnieje tylko po jednej stronie, to jest tylko po "
                 "niewłaściwej."
             ),
             expect="""Walidacja przeglądarkowa jest do obejścia; te same reguły po stronie serwera w jednym źródle.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: bezpieczenstw, wstrzykn, wstrzykniec, uprawnie, spójnośc, spojnosc.""")
]


def fill() -> None:
    register(_T)
