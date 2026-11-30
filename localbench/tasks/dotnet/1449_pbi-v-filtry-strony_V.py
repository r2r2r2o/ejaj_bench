# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pbi-v-filtry-strony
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
"""pbi-v-filtry-strony — Power BI: filtr strony działa inaczej niż filtr wizualizacji

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pbi-v-filtry-strony", domain="powerbi", level=5,
             tags=["statyczna"],
             title="Power BI: filtr strony działa inaczej niż filtr wizualizacji",
             prompt=(
                 "Ten sam filtr ustawiony w innym miejscu daje różne wyniki w kartach "
                 "zbiorczych. Wyjaśnij, jak warstwy ograniczeń się przenikają i jak "
                 "zaprojektować raport, by liczby się zgadzały."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["wizualizacj", "stron", "zasięg", "zasieg", "poziom raportu"],
                 ["nakład", "naklad", "przecin", "częśc wspóln", "czesc wspoln", "wspóln", "wspolna"],
                 ["kart", "agregacj", "liczona na"],
                 ["dokumentacj", "spójnośc testem", "spojnosc testem", "porównan liczb", "porownan liczb"],
             ]),
             solution=(
                 "Filtry nakładają się WARSTWOWO: raport, potem STRONA, potem WIZUALIZACJA — "
                 "każdy zawęża to, co robił poprzedni. Karta podsumowania zwykle NIE ma filtra "
                 "wizualizacji, więc pokazuje wynik szerszy niż tabela obok, gdzie filtr jest "
                 "nałożony — stąd rozbieżność. Projektowanie: (1) trzymać filtry na POZIOMIE "
                 "STRONY (albo wyżej), gdy mają dotyczyć całości, a filtry wizualizacji tylko dla "
                 "wyjątków; (2) dokumentować, co gdzie filtruje; (3) sprawdzać spójność TESTEM: "
                 "te same liczby w różnych miejscach powinny pochodzić z tej samej definicji "
                 "MIARY i tego samego kontekstu; (4) pamiętać, że interakcja między wizualizacjami "
                 "(kliknięcie) też dokłada filtr. Zasada: im mniej poziomów filtrowania, tym "
                 "mniej niespodzianek."
             ),
             expect="""Filtry nakładają się warstwowo raport–strona–wizualizacja; trzymać je na stronie i dokumentować.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kart, agregacj, liczona na, dokumentacj, spójnośc testem, spojnosc testem, porównan liczb, porownan liczb.""")
]


def fill() -> None:
    register(_T)
