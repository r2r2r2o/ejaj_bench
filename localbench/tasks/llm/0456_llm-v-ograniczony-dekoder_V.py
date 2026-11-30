# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-v-ograniczony-dekoder
# verifier_kind=rubric_judge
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""llm-v-ograniczony-dekoder — LLM: wymuszanie formatu wyjścia

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="llm-v-ograniczony-dekoder", domain="llm", level=5,
             title="LLM: wymuszanie formatu wyjścia",
             prompt=(
                 "Chcesz, by model zwracał wyłącznie dane zgodne z podanym kontraktem, bez tekstu "
                 "dookoła. Porównaj dwa podejścia: ograniczanie gramatyką i zwykłe proszenie w "
                 "treści zadania."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["gramatyk", "grammar", "constrained decoding", "ograniczony dekoder"],
                 ["gwarantowan", "zawsze poprawn"],
                 ["narzut", "spowalnia", "overhead", "wolniej"],
                 ["semantycz", "sens", "poprawny składniowo"],
             ]),
             solution=(
                 "Ograniczanie GRAMATYKĄ działa na poziomie dekodowania: przy każdym tokenie "
                 "odrzucane są kontynuacje niezgodne z gramatyką wygenerowaną z JSON SCHEMA. Efekt "
                 "to gwarantowana poprawność składniowa — model nie może wyjść poza format, więc "
                 "wynik da się sparsować zawsze. Koszt: NARZUT obliczeniowy przy każdym kroku i "
                 "potrzeba kompilacji schematu. Zwykłe proszenie w treści zadania jest darmowe, ale "
                 "daje tylko prawdopodobieństwo. Kluczowe: żadna z metod nie pilnuje treści "
                 "SEMANTYCZNEJ — poprawny składniowo JSON może mieć bezsensowne wartości."
             ),
             expect="""Gramatyka daje gwarancję składni za narzut; sens sprawdzać osobno.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: gwarantowan, zawsze poprawn.""")
]


def fill() -> None:
    register(_T)
