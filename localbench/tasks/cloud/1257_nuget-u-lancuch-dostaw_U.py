# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nuget-u-lancuch-dostaw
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
"""nuget-u-lancuch-dostaw — NuGet: nie wiadomo, co dokładnie trafiło do wydania

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nuget-u-lancuch-dostaw", domain="nuget", level=6,
             tags=["statyczna"],
             title="NuGet: nie wiadomo, co dokładnie trafiło do wydania",
             prompt=(
                 "Wydanie zawiera zależności, których nikt nie potrafi wskazać w repozytorium. "
                 "Opisz, jak odtworzyć pełny zestaw zależności i jak zapobiegać takim sytuacjom."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["przechodn", "pośredn", "posredn", "tranzytywn", "drzew", "graf"],
                 ["blokad", "lock", "przypięt", "przypiet", "dokładn", "dokladn", "pin", "manifest"],
                 ["odtworzen", "odtwarzaln", "powtarzaln", "ten sam zestaw", "identyczn", "build"],
                 ["skan", "audyt", "podatnośc", "podatnos", "luk", "cve", "bezpieczeństw", "bezpieczenstw"],
                 ["rejestr", "kanał", "kanal", "zaufan", "wewnętrzn", "wewnetrzn", "proxy", "lustr"],
             ]),
             solution=(
                 "Pełny zestaw to GRAF ZALEŻNOŚCI bezpośrednich i PRZECHODNICH — w pliku projektu "
                 "widać tylko pierwsze, a reszta przychodzi z pakietami. Odtworzenie: wygenerować "
                 "pełne drzewo (albo listę z BLOKADĄ wersji) i porównać z tym, co faktycznie "
                 "trafiło do wydania. Zapobieganie: (1) BLOKADA/ MANIFEST przypiętych wersji w "
                 "repozytorium, wersjonowany razem z kodem, żeby budowanie było ODTWARZALNE; (2) "
                 "publikacja z jednego POTOKU, bez ręcznych instalacji; (3) SKAN podatności i "
                 "AUDYT w każdym wydaniu; (4) ZAUFANE ŹRÓDŁA — własny kanał z lustrem i "
                 "polityką dopuszczania nowych pakietów, żeby nie ciągnąć z dowolnego miejsca; "
                 "(5) przegląd nowych zależności przez człowieka. Zasada: jeśli nie umiesz "
                 "wskazać, skąd pochodzi każdy pakiet w wydaniu, nie masz kontroli nad "
                 "łańcuchem dostaw."
             ),
             expect="""Graf zależności przechodnich; blokada wersji w repozytorium, potok, skan podatności, zaufane źródła.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: odtworzen, odtwarzaln, powtarzaln, ten sam zestaw, identyczn, build.""")
]


def fill() -> None:
    register(_T)
