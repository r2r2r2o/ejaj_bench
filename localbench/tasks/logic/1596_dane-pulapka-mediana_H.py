# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=dane-pulapka-mediana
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""dane-pulapka-mediana — Analiza danych: która miara nie kłamie

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="dane-pulapka-mediana", domain="dane", level=4,
             title="Analiza danych: która miara nie kłamie",
             prompt=("W firmie 9 osób zarabia 4500 zł, a prezes 105 000 zł. Nowy pracownik mówi: "
                     "„Średnia pensja to 13 000 zł, jesteśmy bogaci”. Policz obie miary położenia "
                     "i rozstrzygnij, która lepiej opisuje typowe wynagrodzenie — uzasadnij, "
                     "odnosząc się do wrażliwości na wartości skrajne. Podaj wynik dla obu miar."),
             # 400 tokenów UCINAŁO odpowiedź w środku wyliczenia mediany:
             # w przebiegu 123120 model doszedł do „Uporządkowane…” i tam się
             # skończył (finish=length), a w 045256 podał wynik formatem
             # „Mediana = \(4500\)”, którego żaden wzorzec nie łapał.
             # To zadanie wymaga PODANIA DWÓCH LICZB + uzasadnienia, więc
             # 600 daje miejsce na dokończenie myśli (B.2r).
             max_tokens=600,
             evaluator=must_have([
                 # UWAGA: średnia była w treści (13 600) — teraz prompt podaje INNĄ kwotę,
                 # a poprawna średnia to (9*4500 + 105000)/10 = 145 500/10 = 14 550 zł
                 ["14550", "14 550"],
                 # „4500" jest w treści jako pensja 9 osób, więc samo jej powtórzenie nie może
                 # dawać punktu — wymagamy podania MEDIANY jako WYNIKU (nazwa + wartość razem)
                 # B.2r: model podał wynik formatem „Mediana = \(4500\)” (LaTeX)
                 # — żaden wzorzec tego nie łapał, choć wynik BYŁ poprawny.
                 [["mediana to 4500", "mediana = 4500", "mediana wynosi 4500", "mediana 4500",
                   "mediana to 4 500", "mediana = 4 500", "medianą jest 4500", "mediana jest 4500",
                   "mediana = 4500", "mediana=4500", "mediana: 4500", "mediana 4 500",
                   "mediana = \\(4500", "mediana = 4500 zł"]],
                 [["odporn", "odporna", "skosn", "skośn", "wrazliw", "wrażliw", "outlier",
                   "obserwacj nietypow", "nie typow", "skrajn"]],
             ]),
             expect="Średnia = (9 × 4500 + 105 000) / 10 = 145 500 / 10 = 14 550 zł; mediana = "
                    "4500 zł (piąty i szósty wynik). Mediana lepiej opisuje typowe wynagrodzenie, "
                    "bo jest odporna na obserwacje odstające — jedna pensja prezesa podnosi "
                    "średnią, ale nie medianę. Deklaracja pracownika (13 000) też jest zaniżona.",
             solution="Suma 9 × 4500 + 105 000 = 145 500, więc średnia to 14 550 zł. Mediana to "
                      "4500 zł. Mediana jest odporna na wartości skrajne (outlier), a średnia jest "
                      "wrażliwa — jedna pensja prezesa ją zawyża, choć 9 z 10 osób zarabia 4500 zł.")
]


def fill() -> None:
    register(_T)
