# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=xml-u-streaming-bardzo-duzy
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
"""xml-u-streaming-bardzo-duzy — XML: 5 GB plik i tylko 1 GB RAM (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="xml-u-streaming-bardzo-duzy", domain="xml", level=6, tags=["statyczna"],
             title="XML: 5 GB plik i tylko 1 GB RAM (ultra hard)",
             prompt=(
                 "Masz plik XML 5 GB i 1 GB RAM. Trzeba wyciągnąć rekordy i policzyć agregat. "
                 "Opisz podejście krok po kroku i wskaż, gdziełatwo o błąd."
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["streaming", "strumieni", "iterparse", "sax", "stax", "pull"],
                 ["dom", "drzew", "tree", "cały dokument", "caly dokument", "nie wczyt"],
                 ["clear()", "usuń węzł", "usun wezol", "usun wezol", "element.clear", "zwalniaj"],
                 ["agregat", "suma", "licznik", "przyrostow"],
                 ["namespace", "przestrze", "przestrzen", "uri"],
                 ["błęd", "blad", "encoding", "kodowani", "entity", "pamię"],
             ]),
             solution=(
                 "Tylko parsowanie STRUMIENIOWE (SAX, `iterparse`, StAX) — drzewo DOM nie zmieści "
                 "się w pamięci. Krok po kroku: 1) czytać przyrostowo i po zamknięciu każdego "
                 "rekordu zwalniać węzeł (`elem.clear()`), inaczej pamięć rośnie mimo strumienia; "
                 "2) agregat liczyć przyrostowo (suma + licznik). Łatwe błędy: trzymanie referencji "
                 "do przetworzonych elementów, brak obsługi przestrzeni nazw (tagi z URI nie "
                 "dopasują się do nazw bez prefiksu), złe kodowanie w deklaracji oraz encje/XXE "
                 "włączone w parserze."
             ),
             expect="iterparse/SAX + clear() + agregat przyrostowy; uwaga na namespace i encoding.")
]


def fill() -> None:
    register(_T)
