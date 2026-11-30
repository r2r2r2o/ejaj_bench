# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kod-u-zegary-nieporownywalne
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
"""kod-u-zegary-nieporownywalne — Kod: dwie maszyny i zdarzenia, których nie da się uporządkować (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kod-u-zegary-nieporownywalne", domain="kod",
             level=6,
             title="Kod: dwie maszyny i zdarzenia, których nie da się uporządkować (U)",
             prompt=(
                 "Dwa serwery zapisują zdarzenia do wspólnego logu, każde z własnym czasem "
                 "lokalnym. Zegary są synchronizowane przez NTP z dokładnością do 50 ms, a "
                 "zdarzenia dzieli czasem 5 ms. Po incydencie zespół odtwarza kolejność i "
                 "dochodzi do błędnego wniosku o przyczynie. Co jest fundamentalnie "
                 "nierozwiązywalne i co można zrobić mimo to?"
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["50 ms", "50ms", "dokładnoś", "dokladnos", "niepewnoś", "niepewnos", "margines"],
                 ["5 ms", "5ms", "mniejsz", "mniejsza niż", "mniejszy niż", "bliżej"],
                 ["nie da się", "nie da sie", "nierozstrzygaln", "nierozstrzygal", "nie można",
                  "nie mozna", "nieuporządkow"],
                 ["relacj", "przyczynow", "happens-before", "przed", "częściow", "czesciow",
                  "porządek"],
                 ["identyfikator", "id", "licznik", "wektor", "vector clock", "lamport",
                  "seq", "sekwencj"],
             ]),
             solution=(
                 "Przy dokładności zegarów 50 ms zdarzenia odległe o 5 ms są NIEROZSTRZYGALNE: "
                 "różnica jest mniejsza niż NIEPEWNOŚĆ pomiaru, więc z samych znaczników NIE DA "
                 "SIĘ ustalić, które było pierwsze. To nie kwestia lepszej implementacji, a "
                 "granicy informacji: dwa zegary niezależne zawsze mają skończoną dokładność. Co "
                 "można zrobić: (1) ustalać tylko to, co jest pewne — jeśli różnica czasów "
                 "przekracza margines, kolejność jest wiarygodna; jeśli nie, zapisać „równoległe "
                 "lub nieuporządkowane” i nie wyciągać wniosków; (2) wprowadzić PORZĄDEK "
                 "PRZYCZYNOWY zamiast czasowego: IDENTYFIKATOR korelacji przekazywany między "
                 "usługami, LICZNIK SEKWENCJI w obrębie procesu albo ZEGAR WEKTOROWY (Lamport, "
                 "vector clock), który daje CZĘŚCIOWY porządek — mówi, co wydarzyło się PRZED "
                 "czym, bez odwołania do zegara ściennego; (3) w obrębie jednego procesu używać "
                 "zegara monotonicznego i licznika; (4) w logu zapisywać oba znaczniki (czas "
                 "ścienny i sekwencję) oraz identyfikator węzła, żeby dało się rozpoznać, kiedy "
                 "kolejność jest niepewna. Zasada: porządek zdarzeń w systemie rozproszonym jest "
                 "CZĘŚCIOWY z natury — system, który rekonstruuje pełny porządek z czasów "
                 "lokalnych, produkuje fikcję."
             ),
             expect="50 ms niepewności vs 5 ms różnicy = nierozstrzygalne; trzeba porządku "
                    "przyczynowego (id korelacji, sekwencja, zegar wektorowy).")
]


def fill() -> None:
    register(_T)
