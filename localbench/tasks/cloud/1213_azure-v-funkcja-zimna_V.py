# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=azure-v-funkcja-zimna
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
"""azure-v-funkcja-zimna — Azure: pierwsze wywołanie funkcji trwa kilka sekund

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="azure-v-funkcja-zimna", domain="azure", level=5,
             tags=["statyczna"],
             title="Azure: pierwsze wywołanie funkcji trwa kilka sekund",
             prompt=(
                 "Bezserwerowa funkcja odpowiada w milisekundach, ale po okresie bezruchu "
                 "pierwsze wywołanie trwa kilka sekund. Wyjaśnij przyczynę i trzy różne "
                 "sposoby jej ograniczenia."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["zimn", "cold start", "uruchomien", "instancj", "nowa instancja"],
                 ["zależnoś", "zaleznos", "pakiet", "wczyt", "import", "bibliotek"],
                 ["plan", "premium", "dedykowan", "minimum instancji", "zawsze gotow", "gotow"],
                 ["ciepł", "ciepl", "keep warm", "ping", "podtrzym", "harmonogram"],
                 ["paczk", "warstw", "zmniejsz", "odchudz", "artefakt"],
             ]),
             solution=(
                 "Przyczyna to ZIMNY START: platforma musi przydzielić NOWĄ INSTANCJĘ, uruchomić "
                 "środowisko i WCZYTAĆ ZALEŻNOŚCI, zanim kod zacznie działać. Sposoby: (1) PLAN "
                 "z minimalną liczbą GOTOWYCH instancji (premium/dedykowany), które nie gasną; "
                 "(2) PODTRZYMYWANIE CIEPŁA — wywołanie z HARMONOGRAMU, żeby instancja nie "
                 "została zwolniona; (3) ODCHUDZENIE ARTEFAKTU: mniejszy PAKIET, mniej "
                 "ZALEŻNOŚCI, cache WARSTW — skraca się czas wczytywania. Pierwszy sposób jest "
                 "jedyny pewny; dwa pozostałe zmniejszają szansę, ale nie gwarantują."
             ),
             expect="Zimny start: alokacja i wczytanie zależności; gotowe instancje, podtrzymywanie, odchudzenie paczki.")
]


def fill() -> None:
    register(_T)
