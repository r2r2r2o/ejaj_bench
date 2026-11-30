# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-u-ogon-potoku
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""linux-u-ogon-potoku — Linux: potok kończy się przedwcześnie

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="linux-u-ogon-potoku", domain="linux", level=6,
             title="Linux: potok kończy się przedwcześnie",
             prompt=(
                 "W długim potoku z narzędziem do stronicowania proces producenta kończy się "
                 "kodem błędu, choć dane są poprawne. Wyjaśnij i podaj rozwiązania."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["sigpipe", "13", "sygnał"],
                 ["zamkn", "nie czyta", "skończył czytanie"],
                 ["pipefail", "kod wyjścia", "status"],
                 ["head", "stronicowanie", "pager", "less"],
                 ["ignoruj", "trap", "obsłuż", "zignoruj"],
                 ["buforowan", "flush", "bufor"],
             ]),
             solution=(
                 "To SIGPIPE (sygnał numer 13): druga strona potoku — `head`, `less` albo inny "
                 "PAGER — ZAMKNĄŁ wejście, bo przeczytał tyle, ile chciał, a producent dalej pisze. "
                 "Zapis do zamkniętego potoku kończy proces, a kod wyjścia wygląda jak awaria. "
                 "Dodatkowo `pipefail` sprawia, że status całego potoku bierze pod uwagę każdy "
                 "element, więc „błąd” się uwidacznia. Rozwiązania: IGNOROWAĆ SIGPIPE w producencie "
                 "przez `trap` albo zrezygnować z `pipefail` dla tej konkretnej linii; w skryptach "
                 "używać `head -n` zamiast czytania całości. Osobna sprawa to BUFOROWANIE — bez "
                 "`unbuffer`/`stdbuf` dane i tak lecą porcjami, więc przerwanie widać później."
             ),
             expect="""SIGPIPE gdy pager zamyka wejście; pipefail to uwidacznia; trap/stdbuf.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zamkn, nie czyta, skończył czytanie, buforowan, flush, bufor.""")
]


def fill() -> None:
    register(_T)
