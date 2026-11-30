# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-v-listy-wcięcia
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
"""yaml-v-listy-wcięcia — YAML: lista w mapie i mapa w liście (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-v-listy-wcięcia", domain="yaml", level=5, tags=["statyczna"],
             title="YAML: lista w mapie i mapa w liście (very hard)",
             prompt=(
                 "Konfiguracja ma listę obiektów, z których każdy ma własną listę. Plik się "
                 "wczytuje, ale struktura jest inna niż oczekiwano. Jak czytać i pisać takie "
                 "zagnieżdżenia, żeby nie było pomyłek?"
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["myślnik", "myslnik", "kresk", "- ", "dash"],
                 ["dwukrop", "klucz", "map"],
                 ["wcięcie", "wciecie", "indent", "spacj", "kolumn"],
                 ["ten sam poziom", "tej samej kolumnie", "równo", "rowno", "wyrównan"],
                 ["spacje", "spacji", "nie tabulator", "bez tabulator"],
             ]),
             solution=(
                 "Reguła: MYŚLNIK otwiera element listy, a DWUKROPEK — klucz mapy. Elementy tej "
                 "samej listy muszą zaczynać się w TEJ SAMEJ KOLUMNIE (to samo WCIĘCIE). Klucz "
                 "zagnieżdżonej listy piszemy na tym samym poziomie co inne klucze obiektu, a jej "
                 "elementy wchodzą o dodatkowe WCIĘCIE. Wcięcie robią wyłącznie SPACJE — tabulator "
                 "jest błędem składni."
             ),
             expect="""Myślnik = element listy, dwukropek = klucz; równa kolumna, tylko spacje.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: ten sam poziom, tej samej kolumnie, równo, rowno, wyrównan.""")
]


def fill() -> None:
    register(_T)
