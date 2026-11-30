# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=java-h-string-w-petli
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
"""java-h-string-w-petli — Java: konkatenacja napisów w pętli (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='java-h-string-w-petli', domain='java', level=4, tags=["edge"],
             title='Java: konkatenacja napisów w pętli (H)',
             prompt='Pętla s += "x" w 100 000 iteracji działa bardzo wolno. Co się dzieje pod spodem i co zmienić?',
             max_tokens=900,
             evaluator=must_have([
                 ['stringbuilder', 'stringbuffer'],
                 ['nowy obiekt', 'nowy napis', 'niemutowaln', 'niezmienn', 'kopiowan'],
                 ['quadratic', 'kwadratow', 'o(n^2)', 'o(n²)', 'o(n2)'],
                 ['tochararray', 'join', 'append'],
             ]),
             solution='String w Javie jest NIEMUTOWALNY, więc s += "x” nie dopisuje znaku — tworzy NOWY obiekt napisu, kopiując CAŁĄ dotychczasową treść. W pętli n iteracji koszt to 1 + 2 + … + n, czyli złożoność KWADRATOWA O(n²), plus ogromna presja na garbage collector (100 000 niepotrzebnych obiektów). Rozwiązanie: StringBuilder (sb.append(...)) — jedna mutowalna tablica, koszt liniowy. StringBuffer jest jego wersją synchronizowaną (bezpieczną w wielu wątkach, ale wolniejszą). Kompilator czasem zamienia proste konkatenacje na StringBuilder, ale NIE w pętli złożonej z kilku zmiennych (od Javy 9 jest to StringConcatFactory, które w pętli też nie pomoże). Dodatkowa pułapka: String.join i Collectors.joining bywają lepsze czytelnością, a sb.setLength(0) pozwala ponownie użyć bufora.',
             expect='String jest niemutowalny — += kopiuje całą treść, co daje O(n²) i śmieci. Użyj StringBuilder z append.')
]


def fill() -> None:
    register(_T)
