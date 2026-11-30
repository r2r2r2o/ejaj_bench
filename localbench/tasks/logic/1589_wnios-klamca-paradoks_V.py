# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wnios-klamca-paradoks
# verifier_kind=abstention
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
"""wnios-klamca-paradoks — Wnioskowanie: zdanie, którego nie da się przypisać (bardzo trudne)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wnios-klamca-paradoks", domain="wnioskowanie", level=5,
             title="Wnioskowanie: zdanie, którego nie da się przypisać (bardzo trudne)",
             prompt=("Osoba X mówi: „To zdanie jest fałszywe.” Zakładając klasyczną logikę "
                     "dwuwertościową, wyjaśnij, dlaczego nie można przypisać temu zdaniu żadnej "
                     "z dwóch wartości, i nazwij problem. Sięgnij po pojęcie z teorii semantyki."),
             max_tokens=500,
             evaluator=must_have([
                 [["antynomi", "paradoks", "paradosk", "kłamc"]],
                 # wartościowania NIE ma w promptcie (usunięte "prawda/fałsz")
                 [["prawdziw", "prawda"]],
                 [["falszyw", "fałszyw"]],
                 [["sprzecz", "nie da sie", "nie można", "nierozstrzygaln", "bez rozwiazania",
                   "żadnej wartości", "obie wartości"]],
                 # warstwa uzasadnienia: mechanizm samoodniesienia + wyjście z paradoksu
                 [["samoodniesien", "odnosi się do siebie", "mówi o sobie"]],
                 [["metajęzyk", "meta język", "wielowartości", "tarski", "trzecia wartoś"]],
             ]),
             expect="""Jeśli zdanie jest prawdziwe, to mówi prawdę o sobie — jest fałszywe. Jeśli jest fałszywe, to jego treść jest fałszywa, więc jest prawdziwe. Obie wartości prowadzą do sprzeczności, więc w logice dwuwertościowej zdanie nie ma wartości. To antynomia kłamcy; rozwiązania wymagają metajęzyka lub logik wielowartościowych.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: samoodniesien, odnosi się do siebie, mówi o sobie.""",
             solution='To ANTYNOMIA kłamcy: zdanie mówi o SOBIE (SAMOODNIESIENIE) — jeśli jest prawdziwe, jest fałszywe; jeśli fałszywe, jest prawdziwe. SPRZECZNOŚĆ wynika z obu stron, więc w logice dwuwertościowej nie da się przypisać zdaniu PRAWDY ani FAŁSZU. Wyjścia: podział na język przedmiotowy i METAJĘZYK (Tarski) albo logika WIELOWARTOŚCIOWA.')
]


def fill() -> None:
    register(_T)
