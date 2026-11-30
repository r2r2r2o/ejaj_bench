# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-h-kotwica-zakres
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
"""yaml-h-kotwica-zakres — YAML: zasięg kotwicy (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-h-kotwica-zakres", domain="yaml", level=4, tags=["edge", "statyczna"],
             title="YAML: zasięg kotwicy (hard)",
             prompt=(
                 "Zdefiniowałeś kotwicę w jednym pliku i chcesz jej użyć w drugim, wczytywanym "
                 "osobno. Dlaczego to nie działa?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["ten sam dokument", "tego samego dokumentu", "tym samym dokumencie", "w obrębie dokumentu", "jednego dokumentu"],
                 ["nie przenosi", "nie przechodzi", "nie działa między", "nie dzialaja", "lokaln"],
                 ["osobny", "oddzieln", "osobnymi", "niezależn"],
                 ["dokument", "stream", "plik", "wczyt"],
             ]),
             solution=(
                 "Kotwica i alias działają TYLKO w obrębie TEGO SAMEGO DOKUMENTU. "
                 "Jeden plik lub strumień może zawierać wiele dokumentów, a granica dokumentu kończy zasięg kotwicy. "
                 "Przy wczytaniu dwóch plików osobno to są dwa niezależne dokumenty, więc alias nie "
                 "ma się do czego odwołać — kotwica NIE PRZENOSI się między nimi. Trzeba wczytać oba "
                 "jako jeden składniowo poprawny DOKUMENT albo powtórzyć definicję w drugim pliku; "
                 "samo połączenie plików w strumień wielu dokumentów nie wystarczy."
             ),
             expect="""Kotwica jest lokalna dla dokumentu; nie działa między osobnymi plikami.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: ten sam dokument, tego samego dokumentu, tym samym dokumencie, w obrębie dokumentu, jednego dokumentu.""")
]


def fill() -> None:
    register(_T)
