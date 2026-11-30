# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=hurtownia-v-late-arriving
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""hurtownia-v-late-arriving — Hurtownia: dane spóźnione (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="hurtownia-v-late-arriving", domain="hurtownia", level=5, tags=["statyczna"],
             title="Hurtownia: dane spóźnione (very hard)",
             prompt=(
                 "Fakt dotarł trzy dni po zamknięciu okresu. Co się dzieje z kostką i jak "
                 "zaprojektować ładowanie, żeby raporty nie kłamały?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['dopisać', 'dopisujemy', 'dopisac', 'uzupełniamy', 'uzupelniamy', 'wstawiamy'],
                 ['właściwego okresu', 'wlasciwego okresu', 'okresu sprzedaży', 'do okresu', 'data zdarzenia'],
                 ['przeliczen', 'przelicz', 'reproces', 'ponowne ładowanie', 'ponowne ladowanie'],
                 ['idempotent', 'idempotentn'],
                 ['flaga', 'oznacz', 'komunikat', 'informuj', 'nieostateczn'],
             ]),
             solution=(
                 "Fakt spóźniony trzeba DOPISAĆ do właściwego okresu (nie do dnia załadunku), więc "
                 "agregaty tego okresu przestają być prawdziwe — wymagają PRZELICZENIA (reprocessing) "
                 "dotkniętej partycji. Projektowo: ładowanie idempotentne, partycje przeliczalne, "
                 "a raporty po zamknięciu okresu powinny oznaczać, że dane mogą się zmienić "
                 "(flaga albo komunikat), aby odbiorca nie porównywał liczb z dwóch odczytów."
             ),
             expect="""Dopisać do okresu + przeliczyć partycję + oznaczyć okres jako nieostateczny.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: idempotent, idempotentn.""")
]


def fill() -> None:
    register(_T)
