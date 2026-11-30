# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pbi-u-model-dla-wielu-odbiorcow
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
"""pbi-u-model-dla-wielu-odbiorcow — Power BI: dziesięć raportów z osobnymi modelami tych samych danych

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pbi-u-model-dla-wielu-odbiorcow", domain="powerbi", level=6,
             tags=["statyczna"],
             title="Power BI: dziesięć raportów z osobnymi modelami tych samych danych",
             prompt=(
                 "Każdy zespół zbudował własny model z tego samego źródła i liczby się nie "
                 "zgadzają. Zaproponuj architekturę i wskaż, co jest trudne w utrzymaniu "
                 "wspólnego modelu."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wspóln", "wspoln", "jeden model", "jedno źródło", "jedno zrodlo", "centraln", "warstw"],
                 ["definicj", "metryk", "miar", "miara", "słownik", "slownik", "katalog", "spis"],
                 ["właściciel", "wlasciciel", "odpowiedzialn", "zarzadzan", "zarządzan", "zespół", "zespol", "proces"],
                 ["zmian", "wersjonowan", "wydan", "publikacj", "kontrol", "zatwierdz", "test"],
                 ["elastyczn", "swobod", "potrzeb", "wyjątk", "wyjatk", "obejśc", "obejsc", "obejście", "obejscie"],
             ]),
             solution=(
                 "Architektura: WARSTWA DANYCH wspólna (jeden model albo zestawy danych), na niej "
                 "warstwa MIAR z jednym SŁOWNIKIEM DEFINICJI, a raporty tylko konsumują — nie "
                 "powielają definicji. Kluczowe elementy: (1) SPIS METRYK z definicją, "
                 "właścicielem i wzorem obliczenia; (2) WŁAŚCICIEL modelu i proces zmian "
                 "(zatwierdzanie, WERSJONOWANIE, TESTY regresji definicji); (3) kontrola dostępu "
                 "i publikacji. Trudne: (1) ELASTYCZNOŚĆ — zespoły chcą własnych wyliczeń i "
                 "będą obchodzić wspólny model, jeśli nie ma ścieżki na nową metrykę; (2) tempo "
                 "zmian — jeden model dla wszystkich oznacza, że zmiana dotyka wielu odbiorców i "
                 "wymaga uzgodnień; (3) spójność definicji jest pracą ciągłą, bo „przychód” w "
                 "dwóch działach znaczy co innego i trzeba to rozstrzygnąć; (4) wydajność — "
                 "model obsługujący wszystkich musi być projektowany pod różne pytania, nie pod "
                 "jedno. Wniosek: technika jest łatwiejsza niż uzgodnienie definicji; sukces "
                 "zależy od procesu i właściciela, nie od narzędzia."
             ),
             expect="""Wspólna warstwa danych i miar ze słownikiem definicji; trudne: elastyczność, tempo zmian, uzgodnienie definicji.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: właściciel, wlasciciel, odpowiedzialn, zarzadzan, zarządzan, zespół, zespol, proces.""")
]


def fill() -> None:
    register(_T)
