# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ef-pulapka-lazy-loading
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=bazy_orm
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
"""ef-pulapka-lazy-loading — EF Core: pułapka serializacji encji z nawigacją

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ef-pulapka-lazy-loading", domain="entityframework", kind="text", level=4,
             tags=["statyczna", "edge"],
             title="EF Core: pułapka serializacji encji z nawigacją",
             prompt=("API zwraca `db.Zamowienia.ToList()` i kończy się błędem serializacji albo "
                     "ogromnym JSON-em. Wyjaśnij mechanizm, który prowadzi do zapętlenia grafów "
                     "obiektów, nazwij go i podaj dwa poprawne rozwiązania (jedno po stronie "
                     "zapytania, drugie po stronie modelu odpowiedzi)."),
             max_tokens=1000,
             evaluator=must_have([
                 [["nawigacj", "navigation", "wlasciwosc nawigacyjn", "referencj"]],
                 [["cykliczn", "cycle", "petl", "pętla", "object cycle"]],
                 [["dto", "projekcj", "select"]],
                 [["ignore", "jsonignore", "references", "asnotracking", "include"]],
             ]),
             expect="""Encja ma nawigację zwrotną (Zamowienie → Klient → Zamowienia), więc serializator wpada w cykl albo dociąga cały graf (lazy loading robi N+1). Rozwiązania: projekcja do DTO (`Select(...)`), `AsNoTracking()` + jawne `Include`, albo wyłączenie cykli/`[JsonIgnore]` — ale najczystsze jest DTO.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: cykliczn, cycle, petl, pętla, object cycle.""",
             solution="Nawigacje tworzą cykl Zamowienie→Klient→Zamowienia; serializator się zapętla "
                      "lub dociąga cały graf. Najlepiej: projekcja do DTO (Select), ewentualnie "
                      "AsNoTracking + Include, a ReferenceHandler.IgnoreCycles / [JsonIgnore] "
                      "jako obejście.")
]


def fill() -> None:
    register(_T)
