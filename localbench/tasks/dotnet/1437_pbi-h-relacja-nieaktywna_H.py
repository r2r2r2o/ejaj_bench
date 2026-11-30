# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pbi-h-relacja-nieaktywna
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""pbi-h-relacja-nieaktywna — Power BI: filtr nie dociera do drugiej tabeli

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pbi-h-relacja-nieaktywna", domain="powerbi", level=4,
             tags=["edge", "statyczna"],
             title="Power BI: filtr nie dociera do drugiej tabeli",
             prompt=(
                 "Dwie tabele są powiązane dwiema drogami; filtr działa tylko jedną z nich, a "
                 "druga pozostaje bez zmian. Wyjaśnij, jak działa kierunek filtrowania i jak "
                 "obsłużyć drugą drogę."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["kierunek", "jednokierunk", "dwukierunk", "strzałk", "strzalk", "propagacj", "przepływ"],
                 ["aktywn", "nieaktywn", "nieaktywna", "podstawow", "drugorzędn", "drugorzedn", "relacj"],
                 ["userelationship", "use relationship", "włącz", "wlacz", "aktywuj", "wskazanie relacji"],
                 ["miar", "formuł", "formul", "obliczen", "zależn", "zalezn"],
             ]),
             solution=(
                 "Filtry płyną po RELACJACH zgodnie z KIERUNKIEM: jednokierunkowy idzie od "
                 "strony „jeden” do „wiele”, dwukierunkowy w obie strony. Gdy między tabelami są "
                 "DWIE drogi, jedna jest AKTYWNA (domyślna), a druga NIEAKTYWNA — filtry nią nie "
                 "płyną, dopóki nie zostanie użyta jawnie w formule, wskazaniem relacji w "
                 "obliczeniu MIARY. Rozwiązania: (1) miara, która przy konkretnym pytaniu "
                 "AKTYWUJE drugą relację; (2) przebudowa modelu, żeby została jedna droga (np. "
                 "wspólna tabela dat albo tabela pośrednicząca) — zwykle lepsze, bo model z "
                 "wieloma drogami bywa niejednoznaczny; (3) dwukierunkowy kierunek tylko tam, "
                 "gdzie naprawdę potrzebny, bo wprowadza niejednoznaczności i spadek wydajności."
             ),
             expect="""Kierunek filtrowania i relacja nieaktywna; aktywować w mierze albo uprościć model do jednej drogi.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: userelationship, use relationship, włącz, wlacz, aktywuj, wskazanie relacji, miar, formuł, formul, obliczen, zależn, zalezn.""")
]


def fill() -> None:
    register(_T)
