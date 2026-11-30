# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nuget-v-pakiet-prywatny
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""nuget-v-pakiet-prywatny — NuGet: wewnętrzna biblioteka w publicznym kanale

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nuget-v-pakiet-prywatny", domain="nuget", level=5,
             tags=["statyczna"],
             title="NuGet: wewnętrzna biblioteka w publicznym kanale",
             prompt=(
                 "Firma ma prywatne biblioteki i obawia się, że trafią do publicznego kanału. "
                 "Opisz zasady bezpiecznego publikowania i kontroli, jakie trzeba mieć."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["wewnętrzn", "wewnetrzn", "feed", "rejestr", "kanał firmow", "kanal firmow"],
                 ["klucz", "token", "poświadczen", "poswiadczen", "uprawnie", "wąski zakres", "waski zakres"],
                 ["zewnętrzn", "zewnetrzn", "nuget.org", "przypadkow", "omyłk", "omylk", "publiczny kanał", "publiczny kanal"],
                 ["przegląd", "przeglad", "recenzj", "zatwierdz", "potok", "pipeline", "kontrola na wyjściu"],
                 ["prefiks", "nazw", "zarezerwowan", "identyfikator", "konwencj", "oznaczen"],
             ]),
             solution=(
                 "Trzy warstwy. (1) PUBLIKACJA tylko do PRYWATNEGO KANAŁU (WEWNĘTRZNEGO feedu), z KLUCZAMI o wąskim "
                 "ZAKRESIE (tylko zapis do tego kanału) i UPRAWNIENIAMI przypisanymi do "
                 "automatyzacji, nie do osób. (2) KONTROLA na wyjściu: publikacja wyłącznie z "
                 "POTOKU, który sprawdza, do jakiego kanału idzie, oraz PRZEGLĄD przed "
                 "wydaniem. (3) NAZWY: używać PREFIKSU firmowego i zarezerwować go w kanale "
                 "publicznym, żeby nikt nie opublikował pakietu podszywającego się pod wasz; "
                 "dodatkowo konwencja identyfikatorów i OZNACZEŃ ułatwia wykrycie pomyłki. "
                 "Częsty scenariusz awarii to przypadkowa publikacja z maszyny dewelopera — "
                 "dlatego klucz publiczny nie powinien w ogóle istnieć w środowisku, w którym "
                 "pracują ludzie. Warto też monitorować obcy kanał pod kątem nazw podobnych."
             ),
             expect="""Prywatny kanał i wąskie klucze, kontrola w potoku i przegląd, prefiks nazw zarezerwowany publicznie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wewnętrzn, wewnetrzn, feed, rejestr, kanał firmow, kanal firmow, zewnętrzn, zewnetrzn, nuget.org, przypadkow, omyłk, omylk, publiczny kanał, publiczny kanal.""")
]


def fill() -> None:
    register(_T)
