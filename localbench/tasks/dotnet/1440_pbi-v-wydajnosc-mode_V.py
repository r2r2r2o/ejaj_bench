# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pbi-v-wydajnosc-mode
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
"""pbi-v-wydajnosc-mode — Power BI: raport ładuje się minutami

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pbi-v-wydajnosc-mode", domain="powerbi", level=5,
             tags=["statyczna"],
             title="Power BI: raport ładuje się minutami",
             prompt=(
                 "Raport odświeża się bardzo długo i zajmuje dużo pamięci. Wyjaśnij, od czego to "
                 "zależy, i wskaż trzy kierunki optymalizacji."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["model", "rozmiar", "pamięc", "pamiec", "kolumn", "kardynaln", "licznośc", "licznosc"],
                 ["usun", "zbędn", "zbedn", "kolumn", "tabel", "nie używaj", "nie uzywaj", "szczupł"],
                 ["agregacj", "podsumowan", "wyciąg", "gotow", "preagreg", "sumaryczn"],
                 ["przyrost", "inkrementaln", "partycj", "dodawaj", "nowe dan", "histori", "starsz"],
                 ["typ", "danych", "dziesiętn", "dziesietn", "liczb", "całkowit", "calkowit", "kompresj"],
             ]),
             solution=(
                 "Rozmiar modelu zależy przede wszystkim od LICZBY KOLUMN i ICH LICZNOŚCI "
                 "(kardynalności) oraz od typów danych — kolumny tekstowe o wysokiej kardynalności "
                 "są najdroższe. Kierunki: (1) SZCZUPŁY MODEL — usunąć nieużywane KOLUMNY i "
                 "tabele, dzielić tabele szerokie, zmienić TYPY na oszczędne (liczby całkowite "
                 "zamiast dziesiętnych, klucze numeryczne); (2) AGREGACJE i wyciągi — trzymać "
                 "gotowe PODSUMOWANIA dla najczęstszych pytań, zamiast szczegółów; (3) "
                 "PRZYROSTOWE odświeżanie i PARTYCJE — dociągać tylko NOWE DANE, a HISTORIĘ "
                 "zostawić; (4) na końcu zapytania w źródle — jeśli źródło liczy wolno, żadna "
                 "optymalizacja modelu nie pomoże. Mierzyć trzeba osobno czas ODŚWIEŻENIA i czas "
                 "ZAPYTANIA, bo mają różne przyczyny i różne lekarstwa."
             ),
             expect="Rozmiar zależy od kolumn i kardynalności; szczupły model, agregacje, przyrostowe odświeżanie, typy danych.")
]


def fill() -> None:
    register(_T)
