# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wzorce-u-wzorzec-nie-w-tamtym-miejscu
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""wzorce-u-wzorzec-nie-w-tamtym-miejscu — Wzorce: repozytorium na wierzchu ORM (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wzorce-u-wzorzec-nie-w-tamtym-miejscu", domain="wzorce", level=6,
             tags=["edge"],
             title="Wzorce: repozytorium na wierzchu ORM (U)",
             prompt=(
                 "Zespół owinął Entity Framework w warstwę repozytoriów i jednostkę pracy, żeby "
                 "„odizolować się od bazy”. Po roku mają trzy warstwy przekazywania wywołań, "
                 "zapytania i tak przeciekają, a testy są trudniejsze. Oceń ten projekt i wskaż, "
                 "kiedy taka warstwa ma sens."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 # treść zadania zawiera „repozytorium", „jednostkę pracy", „testy" — punkt
                 # musi wymagać NAZWY mechanizmu (IQueryable, SaveChanges) i oceny
                 ["iqueryable", "linq", "wyrażen", "wyrazen", "kompozyc"],
                 ["savechanges", "context", "kontekst", "unit of work"],
                 ["przekazywanie wywoła", "przekazywanie wywola", "dubluje", "dublowan",
                  "nie ukrywa nic", "przecieka", "nieszczeln"],
                 ["in-memory", "baza w pamięci", "bazy w pamieci", "nie zachowuje się", "zachowanie dostawcy"],
                 ["agregat", "wiele źródeł", "wiele zrodel", "granic", "kilka baz", "wtedy gdy naprawdę"],
             ]),
             solution=(
                 "Warstwa jest najczęściej PRZECIEKIEM, nie ABSTRAKCJĄ: `IQueryable` i LINQ "
                 "pozwalają budować ZAPYTANIA w warstwie wyżej, więc szczegóły dostawcy i tak "
                 "wychodzą na wierzch — albo repozytorium musi udawać ORM i rośnie w "
                 "przekazywanie wywołań (`GetAll`, `Where`, `Include`, `OrderBy`…). Jednostka "
                 "pracy dubluje `SaveChanges` i KONTEKST, które już są jednostką pracy. Testy "
                 "stają się TRUDNIEJSZE, bo trzeba zaślepiać własne repozytorium i dodatkowo "
                 "pilnować zachowania, którego ono nie odwzorowuje (baza IN-MEMORY nie zachowuje "
                 "się jak SQL). Zasada: abstrakcja ma sens, gdy UKRYWA coś, co da się podmienić "
                 "— a przy jednej bazie i jednym ORM nie ukrywa nic. KIEDY ma sens: gdy "
                 "naprawdę wiele źródeł danych, gdy granica agregatu/TRANSKCJI jest częścią "
                 "modelu domeny, gdy zespół chce ograniczyć powierzchnię dostępu do danych. "
                 "Wtedy repozytorium zwraca AGREGATY, nie obiekty zapytań."
             ),
             expect="""Repozytorium nad ORM to przeciek (IQueryable/LINQ), dubluje kontekst i jednostkę pracy, utrudnia testy; sensowne przy wielu źródłach lub granicach agregatów.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: in-memory, baza w pamięci, bazy w pamieci, nie zachowuje się, zachowanie dostawcy.""")
]


def fill() -> None:
    register(_T)
