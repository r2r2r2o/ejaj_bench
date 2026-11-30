# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=xml-h-atrybut-vs-element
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
"""xml-h-atrybut-vs-element — XML: atrybut czy element (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="xml-h-atrybut-vs-element", domain="xml", level=4, tags=["edge", "statyczna"],
             title="XML: atrybut czy element (hard)",
             prompt=(
                 "Kiedy dane w XML umieszcza się w atrybucie, a kiedy w elemencie? Podaj reguły "
                 "i konsekwencję dla walidacji."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["metadan", "opisując", "opisuja", "charakteryz", "właściwoś", "wlasciwos"],
                 ["treść", "tresc", "dane właściwe", "dane wlasciwe", "wartość"],
                 ["nie może", "nie moze", "nie da się", "nie da sie", "nie zawiera", "nie mogą", "nie moga"],
                 ["schemat", "xsd", "dtd", "walidacj", "typowan"],
             ]),
             solution=(
                 "Reguła praktyczna: atrybuty niosą METADANE (identyfikator, jednostka, wersja), "
                 "a elementy — TREŚĆ. Atrybut nie może zawierać struktury (dzieci), więc wszystko, "
                 "co ma się powtarzać lub mieć pod-elementy, musi być elementem. Konsekwencja dla "
                 "walidacji: w XSD atrybuty deklaruje się osobno (`xs:attribute`), z innymi regułami "
                 "niż elementy, więc wybór wpływa na schemat i na to, co da się wyrazić."
             ),
             expect="""Atrybut = metadane bez struktury, element = treść; inna deklaracja w XSD.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nie może, nie moze, nie zawiera, nie mogą, nie moga.""")
]


def fill() -> None:
    register(_T)
