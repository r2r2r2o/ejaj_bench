# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pbi-u-dostep-i-udostepnianie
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""pbi-u-dostep-i-udostepnianie — Power BI: raporty krążą poza kontrolą

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pbi-u-dostep-i-udostepnianie", domain="powerbi", level=6,
             tags=["statyczna"],
             title="Power BI: raporty krążą poza kontrolą",
             prompt=(
                 "Raporty są udostępniane różnymi kanałami i część zawiera dane, których odbiorcy "
                 "nie powinni widzieć. Opisz model upowszechniania raportów i jego zabezpieczenia."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["grupy", "obszar", "przestrzeń", "przestrzen", "workspace", "katalog", "publikacj"],
                 ["rol", "uprawnie", "dostęp", "dostep", "przypisan", "odbiorc", "najmniejsz", "least"],
                 ["udostępnien", "udostepnien", "link", "eksport", "pobran", "pobierz", "wyciąg", "wyciag"],
                 ["wygas", "termin", "odśwież", "odswiez", "przegląd", "przeglad", "okresow", "cykliczn"],
                 ["dane wrażliw", "dane wrazliw", "maskowan", "ogranicz", "polityk", "etykiet", "klasyfikacj"],
             ]),
             solution=(
                 "Podstawa: raporty publikowane w OBSZARACH ROBOCZYCH o jasnym przeznaczeniu, a "
                 "dostęp nadawany przez GRUPY i ROLE, nie przez pojedyncze osoby i nie przez "
                 "swobodne UDOSTĘPNIANIE linków — linki i EKSPORTY omijają kontrolę i wychodzą "
                 "poza system. Ograniczenia: wyłączyć lub zawęzić EKSPORT i POBieranie tam, gdzie "
                 "dane są WRAŻLIWE; stosować POLITYKI ochrony informacji i ETYKIETY klasyfikacji; "
                 "ograniczenia na poziomie WIERSZY dla tych samych raportów dla różnych odbiorców. "
                 "Proces: każdy dostęp ma ODBIORCĘ i podstawę, przegląd uprawnień jest OKRESOWY "
                 "(wygasające dostępy działają lepiej niż „na zawsze”), a raporty nieaktualne są "
                 "WYCOFYWANE. Na końcu: świadomość użytkowników, bo największym wyciekiem jest "
                 "zrzut ekranu — dlatego dane w raporcie powinny być minimalne, a nie „bo może "
                 "się przyda”."
             ),
             expect="Obszary robocze i role przez grupy, ograniczenie linków i eksportu, polityki wrażliwości, cykliczny przegląd.")
]


def fill() -> None:
    register(_T)
