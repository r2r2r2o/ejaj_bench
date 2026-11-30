# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-v-ienumerable-odroczone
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
"""cs-v-ienumerable-odroczone — C#: zapytanie wykonuje się przy wyliczaniu, nie przy tworzeniu (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='cs-v-ienumerable-odroczone', domain='csharp',
             level=5,
             tags=[],
             title='C#: zapytanie wykonuje się przy wyliczaniu, nie przy tworzeniu (V)',
             prompt='Zmienna z wynikiem zapytania jest tworzona raz, a wyliczana wielokrotnie w pętli. Liczba zapytań do bazy rośnie nieoczekiwanie, a raz wynik jest inny niż poprzednio. Co się dzieje?',
             max_tokens=950,
             evaluator=must_have([
                 ['odrocz', 'deferred', 'leniw', 'lazy', 'przy wyliczaniu'],
                 ['ienumerable', 'ienumerator', 'yield'],
                 ['tolist', 'toarray', 'materializ', 'zbuforow', 'wykonanie od razu'],
                 ['kilka razy', 'wielokrotn', 'każdym', 'kazdym', 'raz na iteracj'],
             ]),
             solution='Interfejs IEnumerable opisuje ZAPYTANIE, nie dane — wykonanie jest ODROCZONE do momentu wyliczania (foreach, Count, ToList). Dlatego ta sama zmienna wyliczona KILKA RAZY uruchamia zapytanie ponownie: stąd wiele rund do bazy, a jeśli dane zmieniły się między iteracjami, wynik jest inny. Naprawa: MATERIALIZACJA raz przez ToList albo ToArray, gdy wynik ma być użyty wielokrotnie — wtedy dane są zbuforowane i zapytanie idzie raz. Odwrotna pułapka: ToList wywołane wewnątrz pętli NIE pomaga, jeśli samo jest w środku iteracji — trzeba je wynieść przed pętlę. Uwaga też na wyliczanie po zamknięciu połączenia: odroczone zapytanie wykona się dopiero przy foreach i wtedy może już nie mieć kontekstu.',
             expect="""Interfejs IEnumerable opisuje ZAPYTANIE, nie dane — wykonanie jest ODROCZONE do momentu wyliczania (foreach, Count, ToList).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kilka razy, wielokrotn, każdym, kazdym, raz na iteracj.""")
]


def fill() -> None:
    register(_T)
