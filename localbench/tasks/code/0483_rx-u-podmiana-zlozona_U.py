# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rx-u-podmiana-zlozona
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
"""rx-u-podmiana-zlozona — Regex: wieloetapowa normalizacja tekstu

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rx-u-podmiana-zlozona", domain="regex", level=6,
             title="Regex: wieloetapowa normalizacja tekstu",
             prompt=(
                 "Trzeba ujednolicić zapis numerów telefonów z wielu źródeł: myślniki, spacje, "
                 "nawiasy, prefiks kraju w różnych formach. Opisz architekturę rozwiązania i pułapki."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["etap", "krok", "wieloetapow", "łańcuch"],
                 ["jedn", "normalizacj", "ujednolic"],
                 ["cyfr", "same znaki", "usuń", "wyciąg"],
                 ["prefiks", "kraj", "kierunkow"],
                 ["walidacj", "długoś", "sprawdź", "reguł"],
                 ["test", "przypadk", "zbiór", "weryfikacj"],
             ]),
             solution=(
                 "Zamiast jednego wielkiego wzorca robi się ŁAŃCUCH ETAPÓW, z których każdy ma "
                 "jedno zadanie: wyciągnięcie samych CYFR, potem JEDNOLITA normalizacja prefiksu "
                 "KRAJU, potem WALIDACJA długości i reguł operatora. Taki podział daje się "
                 "testować po kolei i pokazuje, na którym ETAPIE dane się psują. Pułapki: numer "
                 "krajowy i międzynarodowy mają różną długość, więc obcięcie prefiksu musi być "
                 "warunkowe; część źródeł podaje numer wewnętrzny. Każdy etap trzeba pokryć "
                 "ZBIOREM PRZYPADKÓW, bo inaczej poprawka dla jednego formatu psuje inny."
             ),
             expect="""Łańcuch etapów: cyfry, prefiks, walidacja; testy na zbiorze przypadków.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: jedn, normalizacj, ujednolic.""")
]


def fill() -> None:
    register(_T)
