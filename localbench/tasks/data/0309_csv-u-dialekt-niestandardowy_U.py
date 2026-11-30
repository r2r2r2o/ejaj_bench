# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=csv-u-dialekt-niestandardowy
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
"""csv-u-dialekt-niestandardowy — CSV: niestandardowy dialekt (tylda, pipe) (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="csv-u-dialekt-niestandardowy", domain="csv", level=6, tags=["statyczna"],
             title="CSV: niestandardowy dialekt (tylda, pipe) (ultra hard)",
             prompt=(
                 "Dostajesz plik, w którym separatorem jest `|`, cytowanie tyldą `~`, a w polach są "
                 "zarówno `|`, jak i tyldy. Zaproponuj sposób wczytania i wyjaśnij, dlaczego "
                 "proste `split('|')` nie wystarczy."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ['quotechar=', 'quotechar', 'znak cytowania'],
                 ['regex', 'wyrażeniem regularnym', 'wyrazenie regularne', 'parserze'],
                 ['cytowan', 'w polu', 'wewnątrz pola', 'w środku pola'],
                 ['escapechar=', 'escapechar', 'podwojen', 'podwojenie tyldy'],
                 ['dialect', 'register_dialect', 'csv.reader', 'pełny dialekt'],
                 ['nie da się odróżnić', 'nie da sie odroznic', 'dwuznaczn', 'niejednoznacz'],
             ]),
             solution=(
                 "Trzeba podać pełny dialekt: `delimiter='|'`, `quotechar='~'` oraz — jeśli escape "
                 "jest osobny — `escapechar`. `split('|')` nie wystarczy, bo separator może "
                 "wystąpić WEWNĄTRZ pola cytowanego i wtedy split rozjedzie rekord na kawałki. "
                 "Dodatkowo trzeba zdecydować (najlepiej REGEX-em albo własnym parserzem), jak w cytowanym polu zapisana jest tylda "
                 "(podwojenie albo escapechar), inaczej nie da się odróżnić treści od zamknięcia "
                 "cytatu. Najlepiej zarejestrować dialekt (`csv.register_dialect`) i użyć `csv.reader`."
             ),
             expect="""delimiter='|' + quotechar='~' + reguła escape; split psuje pola cytowane.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: regex, wyrażeniem regularnym, wyrazenie regularne, parserze, escapechar=, escapechar, podwojen, podwojenie tyldy, dialect, register_dialect, csv.reader, pełny dialekt odróżnić odroznic, dwuznaczn, niejednoznacz.""")
]


def fill() -> None:
    register(_T)
