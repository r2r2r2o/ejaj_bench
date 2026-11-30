# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=msbuild-v-cel-nakladany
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
"""msbuild-v-cel-nakladany — MSBuild: dwa pliki definiują ten sam cel i jeden znika

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="msbuild-v-cel-nakladany", domain="msbuild", level=5,
             tags=["statyczna"],
             title="MSBuild: dwa pliki definiują ten sam cel i jeden znika",
             prompt=(
                 "W dwóch dołączanych plikach zdefiniowano krok o tej samej nazwie, a po "
                 "przebudowie uruchamia się tylko jeden — bez ostrzeżenia. Wyjaśnij regułę i jak "
                 "poprawnie rozszerzyć istniejący krok."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["późniejsz", "pozniejsz", "ostatni", "nadpis", "wygrywa", "zastęp", "zastep"],
                 ["identyfik", "klucz tożsamośc", "klucz tozsamosc", "tożsamośc definicj"],
                 ["zaczep", "beforetargets", "aftertargets", "depends", "dołącz do istniej", "dolacz do istniej"],
                 ["zamiar", "świadom", "swiadom", "jaw", "ostrzeż", "ostrzez", "nazw własn", "nazw wlasn"],
             ]),
             solution=(
                 "Cele mają IDENTYFIKATOR równy NAZWIE: definicja PÓŹNIEJSZA ZASTĘPUJE wcześniejszą "
                 "bez ostrzeżenia, bo pliki są czytane w kolejności, a importy włączane w "
                 "miejscu. Aby ROZSZERZYĆ istniejący cel, nie definiuje się go ponownie, tylko "
                 "podpina się do NIEGO przez ZACZEPY (beforetargets/aftertargets) albo przez "
                 "zależność. Reguła praktyczna: nadawać celom NAZWY WŁASNE, unikalne w "
                 "rozwiązaniu, a jeśli nadpisanie jest ZAMIAREM, robić to ŚWIADOMIE i z "
                 "komentarzem. Warto też włączyć ostrzeżenia o nadpisywanych definicjach, bo "
                 "cisza jest tu najgroźniejsza — kod „nie działa” bez żadnego komunikatu."
             ),
             expect="""Późniejsza definicja zastępuje wcześniejszą; rozszerzać przez zaczepy, nazwy własne i świadome nadpisania.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: identyfik, klucz tożsamośc, klucz tozsamosc, tożsamośc definicj.""")
]


def fill() -> None:
    register(_T)
