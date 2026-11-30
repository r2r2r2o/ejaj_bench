# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=gcp-v-instancja-zniknela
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
"""gcp-v-instancja-zniknela — GCP: maszyna w grupie sama się zrestartowała i straciła dane

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="gcp-v-instancja-zniknela", domain="gcp", level=5,
             tags=["statyczna"],
             title="GCP: maszyna w grupie sama się zrestartowała i straciła dane",
             prompt=(
                 "Maszyna należąca do grupy zarządzanej została zastąpiona nową, a pliki "
                 "zapisane lokalnie zniknęły. Wyjaśnij, dlaczego tak działa ten mechanizm "
                 "i co trzeba zmienić w projekcie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["szablon", "template", "tworzon", "odtwarz", "deklaracj"],
                 ["stan", "ulotn", "efemeryczn", "dysk", "lokalny", "ginie", "przepada"],
                 ["grupa", "autoscal", "napraw", "health", "zastęp", "zastep", "wymian"],
                 ["magazyn", "trwał", "trwal", "zewnętrzn", "zewnetrzn", "montowan", "sieciow", "sieciow"],
                 ["start", "uruchomieni", "konfiguracj", "skrypt", "nie zapisuj", "bezstanow"],
             ]),
             solution=(
                 "Maszyna w GRUPIE ZARZĄDZANEJ jest ODTWARZANA z SZABLONU: grupa pilnuje stanu "
                 "deklarowanego, więc po awarii, skalowaniu albo ręcznym usunięciu tworzy NOWĄ "
                 "instancję z szablonu. DYSK LOKALNY jest ULOTNY i PRZEPADA razem z instancją. "
                 "Dane trwałe muszą leżeć w MAGAZYNIE SIECIOWYM montowanym przy starcie albo w "
                 "usłudze zarządzanej. Druga zasada: instancja ma być BEZSTANOWA — wszystko, co "
                 "potrzebne do działania, odtwarza KONFIGURACJA i SKRYPT URUCHOMIENIOWY, bo "
                 "ręczne zmiany na maszynie też znikną przy następnej wymianie."
             ),
             expect="""Szablon i odtwarzanie; dysk lokalny ulotny, dane w magazynie sieciowym, instancja bezstanowa.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: grupa, autoscal, napraw, health, zastęp, zastep, wymian.""")
]


def fill() -> None:
    register(_T)
