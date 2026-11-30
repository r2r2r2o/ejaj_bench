# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-u-hedging-academic
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""en-u-hedging-academic — English: hedging in academic writing (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.meaning_guards import wrap as meaning_guard

_T: list[Task] = [
    Task(key="en-u-hedging-academic", domain="angielski", level=6, tags=["statyczna"],
             title="English: hedging in academic writing (ultra hard)",
             prompt=(
                 "Zamień zdanie „This proves that social media destroys democracy” na wersję "
                 "akademicką i wyjaśnij, jakie zabiegi zastosowałeś."
             ),
             max_tokens=700,
             evaluator=meaning_guard(must_have([
                 ["suggests", "indicates", "may", "might", "appears", "seems"],
                 ["hedg", "osłabien", "oslabien", " złagodzen", "zlagodzen", "ostrożn"],
                 ["proves", "dowodzi", "nie do udowodnienia", "zbyt kategoryczn", "absolutn"],
                 ["contribute", "contributes to", "is associated with", "correlat", "korelu"],
                 ["not all", "some", "tendenc", "w pewnym stopniu", "ogranicz"],
                 ["evidence", "findings", "badania", "dane wskazuj", "literatura"],
             ]), 'hedge'),
             solution=(
                 "Wersja: „The available EVIDENCE suggests that social media may CONTRIBUTE TO the "
                 "erosion of democratic norms in SOME contexts.” Zastosowane zabiegi: HEDGING — "
                 "czasowniki modalne (`may`, `might`) i słabsze orzeczenia (`suggests`, "
                 "`indicates`) zamiast `proves`; `proves` jest ZBYT KATEGORYCZNY, bo badania "
                 "zwykle nie DOWODZĄ przyczynowości, tylko ją sugerują. Zamiast „destroys” — "
                 "`may contribute to` osłabia pewność, ale zachowuje sugestię częściowej "
                 "przyczynowości; `is associated with` opisuje związek bez twierdzenia o przyczynie. "
                 "Ograniczenie zakresu (`in some contexts`, `not all`, `tendency`) i odniesienie "
                 "do BADAŃ/`findings` zamiast gołej tezy."
             ),
             expect="""Hedging: suggests/may, ograniczenie zakresu; may contribute to sugeruje przyczynowość, is associated with wskazuje związek.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: proves, dowodzi, nie do udowodnienia, zbyt kategoryczn, absolutn, evidence, findings, badania, dane wskazuj, literatura.""")
]


def fill() -> None:
    register(_T)
