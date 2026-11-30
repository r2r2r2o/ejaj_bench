# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kt-h-funkcja-rozszerzajaca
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
"""kt-h-funkcja-rozszerzajaca — Kotlin: własna funkcja dla typu nie jest widoczna w innym pliku

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kt-h-funkcja-rozszerzajaca", domain="kotlin", level=4,
             tags=["edge"],
             title="Kotlin: własna funkcja dla typu nie jest widoczna w innym pliku",
             prompt=(
                 "W jednym pliku działa wywołanie funkcji, która wygląda jak metoda obcego "
                 "typu, w innym ten sam kod się nie kompiluje. Wyjaśnij regułę widoczności i "
                 "jak to naprawić."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["import", "importow", "wciągn", "wciagn", "wciągnięc", "wciagniec"],
                 ["rozszerzen", "extension", "dopis", "dodatkow", "obca funkcja"],
                 ["statyczn", "nie modyfikuje", "nie zmienia klasy", "nie dodaje do typu", "nie jest członkiem", "nie jest czlonkiem"],
                 ["pakiec", "moduł", "modul", "kompilacj", "deklaracj"],
             ]),
             solution=(
                 "Funkcja ROZSZERZAJĄCA to zwykła funkcja najwyższego poziomu z dodatkowym "
                 "parametrem odbiorcy — nie jest członkiem typu i nie trafia do jego "
                 "definicji. Widzi ją tylko ten plik, do którego została WCIĄGNIĘTA przez "
                 "IMPORT; w innych PLIKACH trzeba ją JAWNIE IMPORTować (albo trzymać w tym "
                 "samym PAKIECIE). Kolejna konsekwencja: rozszerzenie jest rozstrzygane STATYCZNIE i "
                 "NIE modyfikuje klasy — nie da się nim przesłonić istniejącej metody, a przez "
                 "referencję typu bazowego wywoła się wersja zadeklarowana dla tego typu."
             ),
             expect="""Rozszerzenie to funkcja zewnętrzna wymagająca importu; rozstrzygana statycznie, nie zmienia klasy.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: pakiec, moduł, modul, kompilacj, deklaracj.""")
]


def fill() -> None:
    register(_T)
