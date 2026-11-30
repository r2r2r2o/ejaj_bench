# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=js-h-operator-plus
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
"""js-h-operator-plus — JavaScript: suma liczb wyszła jako tekst

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="js-h-operator-plus", domain="javascript", level=4,
             tags=["edge", "statyczna"],
             title="JavaScript: suma liczb wyszła jako tekst",
             prompt=(
                 "Funkcja ma dodać dwie liczby z pól formularza, a zamiast sumy zwraca ich "
                 "sklejenie. Wyjaśnij, skąd bierze się taki wynik, i jak doprowadzić do "
                 "dodawania liczbowego, nie psując obsługi wartości pustej."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["konwersj", "konwersja", "rzutowan", "koercj", "przekształc", "przeksztalc"],
                 ["tekst", "napis", "string", "łańcuch", "lancuch", "znak"],
                 ["pierwszeństw", "pierwszenstw", "kolejnoś", "kolejnos", "łączen", "laczen", "konkatenacj"],
                 ["number", "parseint", "parsefloat", "wartość liczbow", "wartosc liczbow", "rzutuj"],
             ]),
             solution=(
                 "Operator dodawania ma DWA znaczenia: liczbowe i SKLEJANIE, a rozstrzyga o "
                 "nim KOERCJA typów — jeśli którykolwiek operand jest TEKSTEM, wynik jest "
                 "tekstem. Wartość z pola formularza zawsze przychodzi jako TEKST, więc "
                 "operator łączy NAPISY zamiast dodawać (i ma PIERWSZEŃSTWO łączenia przy "
                 "łańcuchu). Poprawnie: jawnie konwertować przez NUMBER (albo PARSEINT/ "
                 "PARSEFLOAT z podstawą) i osobno obsłużyć wartość pustą oraz niepoprawną — "
                 "inaczej z pustego pola powstaje zero albo nie-liczba, która zatruwa dalsze "
                 "obliczenia. Uwaga na operator dodawania z pustym tekstem: daje sklejenie, nie "
                 "zero."
             ),
             expect="""Koercja: tekst wygrywa i daje konkatenację; jawna konwersja z obsługą pustej wartości.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: number, parseint, parsefloat, wartość liczbow, wartosc liczbow, rzutuj.""")
]


def fill() -> None:
    register(_T)
